# Phone camera lens, 4 elements, 4.6 mm, f/2.8, embodiment 1

- lens: US6950246B2/embodiment-1
- source: US6950246B2
- example: Embodiment 1, numerical data 1 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Olympus Corporation from the patent "Imaging optical system and apparatus
using the same". It has 4 elements and 3 aspheric surfaces. The focal length is 4.6 mm at f/2.8,
with a half field of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.95 | 0.87 | 1.5091 / 56.2 | element 1 |
| 2 | 233.13 | 0.1 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | -2.27 | 0.6 | 1.5839 / 30.2 | element 2, asphere |
| 5 | -4.14 | 0.1 | air |  |
| 6 | -5.47 | 1.41 | 1.5091 / 56.2 | element 3 |
| 7 | -0.97 | 0.1 | air | asphere |
| 8 | 9.2 | 0.7 | 1.5839 / 30.2 | element 4 |
| 9 | 1.31 | 0.63 | air | asphere |
| 10 | infinity | 1.5 | air |  |
| 11 | infinity | -0.02047937 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0.58166 | -2.9072E-02 | 3.2484E-02 | -3.8009E-03 |
| 7 | -2.9953 | -4.7166E-02 | 1.0868E-02 | 0 |
| 9 | -7.6191 | -6.7292E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.0184 | printed | Embodiment 1, numerical data 1 in text.md |
| image | image distance | from the last surface | 0 | mm | 0.05 | printed | numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.5685). The
  printed focal length is rounded.
- **Doubtful values:** a ray tracer gives another value than this: `f` (calculated 4.568). The radii
  are printed with two decimals only, which explains such a difference for the strong rear lenses.
  The image lies within 0.03 mm of the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

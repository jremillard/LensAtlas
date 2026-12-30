# Phone camera lens, 4 elements, 4.65 mm, f/2.8, embodiment 4

- lens: US6950246B2/embodiment-4
- source: US6950246B2
- example: Embodiment 4, numerical data 4 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Olympus Corporation from the patent "Imaging optical system and apparatus
using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 4.65 mm at f/2.8,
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
| 1 | 3.8 | 0.91 | 1.8061 / 40.9 | element 1 |
| 2 | 14.15 | 0.21 | air |  |
| 3 | infinity | 1.14 | air | stop |
| 4 | -2.61 | 0.95 | 1.5091 / 56.2 | element 2, asphere |
| 5 | -2.1 | 0.05 | air | asphere |
| 6 | -4.06 | 1.58 | 1.5091 / 56.2 | element 3, asphere |
| 7 | -0.88 | 0.2 | air | asphere |
| 8 | infinity | 0.5 | 1.5839 / 30.2 | element 4, asphere |
| 9 | 0.91 | 0.61 | air | asphere |
| 10 | infinity | 0.88 | air |  |
| 11 | infinity | 0.02007677 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.69628 | -2.078E-02 | -2.1734E-02 | 1.0103E-02 |
| 5 | -1.674 | 1.7428E-02 | -6.485E-03 | 0 |
| 6 | 2.2608 | 3.0315E-02 | -1.4105E-03 | 0 |
| 7 | -3.4614 | -2.8465E-02 | 5.5681E-03 | 0 |
| 8 | 0 | -4.2958E-03 | 4.5975E-04 | 0 |
| 9 | -6.3059 | -1.3126E-02 | 4.0147E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | Embodiment 4, numerical data 4 in text.md |
| image | image distance | from the last surface | 0 | mm | 0.05 | printed | numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.7222). The
  printed focal length is rounded.
- **Doubtful values:** a ray tracer gives another value than this: `f` (calculated 4.722). The radii
  are printed with two decimals only, which explains such a difference for the strong rear lenses.
  The image lies within 0.03 mm of the printed plane.
- Surface 8 is printed with the radius 62.03 and k = -3.5486e+19. With such a constant the base
  curve is flat to less than a nanometer, so it is entered as a plane; only the aspheric terms
  remain.
- The table was read by an AI from the text of the patent and traced before it was taken.

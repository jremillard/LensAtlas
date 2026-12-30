# Phone camera lens, 4 elements, 4.7 mm, f/2.08, embodiment 3

- lens: US6950246B2/embodiment-3
- source: US6950246B2
- example: Embodiment 3, numerical data 3 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.08
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Olympus Corporation from the patent "Imaging optical system and apparatus
using the same". It has 4 elements and 8 aspheric surfaces. The focal length is 4.7 mm at f/2.08,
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
| 1 | 1.9 | 1.22 | 1.5091 / 56.2 | element 1, asphere |
| 2 | 5.28 | 0.1 | air | asphere |
| 3 | infinity | 0.63 | air | stop |
| 4 | -1.51 | 1.18 | 1.5091 / 56.2 | element 2, asphere |
| 5 | -1.49 | 0.05 | air | asphere |
| 6 | -4.39 | 1.46 | 1.5091 / 56.2 | element 3, asphere |
| 7 | -1.13 | 0.1 | air | asphere |
| 8 | infinity | 0.5 | 1.5839 / 30.2 | element 4, asphere |
| 9 | 1.42 | 0.44 | air | asphere |
| 10 | infinity | 1.32 | air |  |
| 11 | infinity | 0.04513275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.37539 | 1.2801E-02 | 6.8695E-03 | 0 |
| 2 | 15.098 | -3.294E-03 | -2.5345E-02 | 0 |
| 4 | 1.3544 | -2.1703E-02 | -6.3127E-03 | -8.1155E-03 |
| 5 | -1.2296 | -3.3113E-03 | -1.1439E-02 | 0 |
| 6 | 1.966 | 9.3712E-03 | 2.7884E-03 | 0 |
| 7 | -4.0965 | -3.0803E-02 | 5.7752E-03 | 0 |
| 8 | 0 | -1.7624E-03 | 1.5002E-04 | 0 |
| 9 | -9.6398 | -9.4524E-03 | 7.8945E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.0188 | printed | Embodiment 3, numerical data 3 in text.md |
| image | image distance | from the last surface | 0 | mm | 0.05 | printed | numerical data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.7747). The
  printed focal length is rounded.
- **Doubtful values:** a ray tracer gives another value than this: `f` (calculated 4.775). The radii
  are printed with two decimals only, which explains such a difference for the strong rear lenses.
  The image lies within 0.05 mm of the printed plane.
- Surface 8 is printed with the radius 143.88 and k = -3.5486e+19. With such a constant the base
  curve is flat to less than a nanometer, so it is entered as a plane; only the aspheric terms
  remain.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Wide-angle lens, 12 elements, 7.2 mm, f/3.55

- lens: US9989742B2/table-10
- source: US9989742B2
- example: Table 10, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: 3.55
- half_field_deg: 48.44
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, imaging device, and method
for manufacturing the optical system". It has 12 elements and 3 aspheric surfaces. The focal length
is 7.2 mm at f/3.55, with a half field of 48.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.435 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.7198 | 7.4084 | 1.5168 / 63.88 | element 1 |
| 2 | 85.2163 | 5.528 | air |  |
| 3 | 40.9646 | 1.6 | 1.69412 / 53.35 | element 2 |
| 4 | 9.2893 | 8.51 | air | asphere |
| 5 | -185.386 | 1 | 1.77387 / 47.25 | element 3 |
| 6 | 13.9269 | 4.1 | air | asphere |
| 7 | 59.8385 | 1 | 1.49782 / 82.57 | element 4 |
| 8 | 14.0189 | 3.55 | 1.834 / 37.18 | element 5 |
| 9 | 123.5879 | 15.785 | air |  |
| 10 | 79.9753 | 1.35 | 1.58144 / 40.98 | element 6 |
| 11 | -39.3744 | 1 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 13.2562 | 2 | 1.49782 / 82.57 | element 7 |
| 14 | -15.04 | 0.8 | 1.744 / 44.8 | element 8 |
| 15 | 26.7221 | 1.33 | air |  |
| 16 | 13.3337 | 0.8 | 1.85026 / 32.35 | element 9 |
| 17 | 10.0972 | 3.15 | 1.5168 / 63.88 | element 10 |
| 18 | -24.7694 | 4.44 | air |  |
| 19 | 53.6117 | 4 | 1.49782 / 82.57 | element 11 |
| 20 | -10.0893 | 1 | 1.77387 / 47.25 | element 12 |
| 21 | -46.0788 | 8.95 | air | asphere |
| 22 | infinity | 2.79 | 1.5168 / 64.11 |  |
| 23 | infinity | 1.835694 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.1413 | 2.64855E-04 | -1.3881E-06 | 1.32889E-08 | -6.76083E-11 |
| 6 | -5.2267 | 2.73709E-04 | -1.40274E-06 | 1.65481E-08 | -4.59585E-11 |
| 21 | -0.2452 | 1.41639E-04 | 1.03122E-06 | -6.77508E-09 | 2.70786E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.051 | printed | lens table of Table 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.162 | mm | 0.00865 | printed | lens table of Table 10 in text.md |
| ih | image height of the chief ray, magnitude | 48.435 deg | 8 | mm | 0.16 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.83569). The
  patent means something else, or the number was misread.
- The space after surface 2, 9, 11, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

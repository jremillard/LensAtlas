# Wide-angle lens, 12 elements, 20.5 mm, f/3.98

- lens: US12298593B2/example-11
- source: US12298593B2
- example: Example 11, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.5
- f_number: 3.98
- half_field_deg: 49.73
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 12 elements and 6 aspheric surfaces. The focal
length is 20.5 mm at f/3.98, with a half field of 49.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7319 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.0633 | 2.7 | 1.63854 / 55.34 | element 1 |
| 2 | 18.2077 | 12.4865 | air | asphere |
| 3 | 495.8681 | 2 | 1.832199 / 40.1 | element 2 |
| 4 | 44.2568 | 9.5236 | air | asphere |
| 5 | 52.5025 | 4.8 | 1.903658 / 31.31 | element 3 |
| 6 | 159.6343 | 19.4177 | air |  |
| 7 | 57.0442 | 1.3 | 1.903658 / 31.31 | element 4 |
| 8 | 30.3255 | 4.5545 | 1.834 / 37.18 | element 5 |
| 9 | -195.4912 | 5.8637 | air |  |
| 10 | 34.2035 | 4.3182 | 1.48749 / 70.32 | element 6 |
| 11 | -47.4756 | 2.2701 | 1.784696 / 26.29 | element 7 |
| 12 | 111.8345 | 4.0208 | air |  |
| 13 | infinity | 3 | air | stop |
| 14 | infinity | 5.4611 | air |  |
| 15 | 47.8005 | 3.0298 | 1.801 / 34.92 | element 8, asphere |
| 16 | -89.2527 | 1.393 | air | asphere |
| 17 | 147.9048 | 1.2 | 1.717 / 47.97 | element 9 |
| 18 | 18.1175 | 5.5049 | 1.49782 / 82.57 | element 10 |
| 19 | -21.4691 | 3.5448 | air |  |
| 20 | -28.3302 | 1.3 | 1.800999 / 34.97 | element 11, asphere |
| 21 | 40.6201 | 1.9545 | air |  |
| 22 | 42.1307 | 3.1144 | 1.5168 / 64.13 | element 12, asphere |
| 23 | infinity | 19.0966 | air |  |
| 24 | infinity | 1.6 | 1.5168 / 64.13 |  |
| 25 | infinity | 0.9537 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1 | 8.83674E-06 | 1.69121E-08 | -7.80852E-13 |
| 4 | -1 | 4.63846E-06 | -4.54541E-09 | 8.68492E-12 |
| 15 | -1 | -1.84011E-05 | -1.16137E-07 | 2.01508E-10 |
| 16 | 0 | 2.4823E-06 | -1.3857E-08 | -4.12767E-09 |
| 20 | -1 | 6.56671E-05 | -4.14077E-07 | 7.3029E-11 |
| 22 | 0 | -9.56724E-05 | 5.39674E-07 | -2.0438E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.5 | mm | 0.082 | printed | lens table of Example 11 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.65029 | mm | 0.0866 | printed | lens table of Example 11 in text.md |
| ih | image height of the chief ray, magnitude | 49.7319 deg | 22.1 | mm | 0.442 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 23.158), `ih`
  (calculated 23.1478). The patent means something else, or the number was misread.
- The space after surface 6, 9, 12, 14, 19, 25 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.

# Camera lens, 4 elements, 100.006 mm

- lens: US5999332A/embodiment-2
- source: US5999332A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.006
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Compact wide-angle lens". It has 4
elements and one aspheric surface. The focal length is 100.006 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 3.6864 behind surface 6, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.6375 | 1.7033 | 1.80517 / 25.5 | element 1 |
| 2 | -76.4257 | 0.3005 | air |  |
| 3 | 13.8128 | 4.3607 | 1.49023 / 57.6 | element 2, asphere |
| 4 | 13.7595 | 3.6273 | air |  |
| 5 | 57.1861 | 5.4092 | 1.6968 / 55.6 | element 3 |
| 6 | -57.1861 | 27.7554 | air |  |
| 7 | -35.0578 | 2.6045 | 1.54869 / 45.4 | element 4 |
| 8 | -82.8068 | 54.304193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.22565 | -2.78589E-06 | -1.33536E-11 | -7.8994E-18 | -1.00607E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.006 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 59.306 | mm | 0.237 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints this distance as the "position of focus" behind surface 6. The focus is not
  there, so it is read as the place of the stop.
- The back focus of 59.306 is a misprint for 54.306: the patent also prints the length of 100.067
  from surface 1 to the image, and the table adds up to 45.761.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 54.3042). The
  patent means something else, or the number was misread.

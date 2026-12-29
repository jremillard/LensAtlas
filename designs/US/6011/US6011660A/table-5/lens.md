# Miniature camera lens, 2 elements, 4.99 mm, f/2.07

- lens: US6011660A/table-5
- source: US6011660A
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.07
- half_field_deg: 36.5
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 2
elements and 4 aspheric surfaces. The focal length is 4.99 mm at f/2.07, with a half field of 36.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.077 | 4.9 | 1.49217 / 57.3 | element 1, asphere |
| 2 | -3.872 | 0.1 | air | asphere |
| 3 | 4.039 | 4.6 | 1.49217 / 57.3 | element 2, asphere |
| 4 | 9.616 | 1 | air | asphere |
| 5 | infinity | 0.8 | 1.51825 / 63.8 |  |
| 6 | infinity | 1.482977 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.2159E-03 | 1.42077E-06 | -2.95315E-10 | -6.99357E-13 |
| 2 | 0 | 2.90113E-03 | 5.41565E-08 | -4.32572E-10 | -7.19208E-13 |
| 3 | 0 | 1.74368E-03 | 1.40212E-07 | -5.18379E-10 | -8.51504E-13 |
| 4 | 0 | 4.4244E-03 | -3.29142E-07 | -5.32774E-10 | -8.60849E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.98 | mm | 0.0119 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 3.0099). The
  patent means something else, or the number was misread.

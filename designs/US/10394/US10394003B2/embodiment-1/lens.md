# Miniature camera lens, 7 elements, 4.258 mm, f/2

- lens: US10394003B2/embodiment-1
- source: US10394003B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.258
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.258 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.982 | 0.507 | 1.7098 / 56.1 | element 1, asphere |
| 2 | 4.315 | 0.063 | air | asphere |
| 3 | 5.588 | 0.287 | 1.6355 / 24 | element 2, asphere |
| 4 | 2.511 | 0.06 | air | asphere |
| 5 | 3.261 | 0.509 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 22.265 | 0.3 | air | asphere |
| 7 | -6.08 | 0.285 | 1.7197 / 22.34 | element 4, asphere |
| 8 | 111.844 | 0.046 | air | asphere |
| 9 | 5 | 0.428 | 1.6508 / 24 | element 5, asphere |
| 10 | 10.274 | 0.225 | air | asphere |
| 11 | 2.251 | 0.662 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 4.046 | 0.766 | air | asphere |
| 13 | -856.5687 | 0.387 | 1.6355 / 24 | element 7, asphere |
| 14 | 4.506203 | 0.264 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.099038 | -0.006514078 | 0.003251111 | -0.005830048 | 3.23E-05 | -1.01599E-04 | -8.81E-05 | 2.53E-05 |
| 2 | 0.3116 | 0.045454893 | -0.1904935 | 0.21317882 | -0.11356868 | 0.019150876 | 0.006175913 | -0.002306476 |
| 3 | -9.5197 | 0.068745603 | -0.27129038 | 0.31207335 | -0.16151104 | 0.035450424 | 0.001723808 | -0.001802148 |
| 4 | 1.294268 | 0.059037227 | -0.19734298 | 0.14465985 | -0.043692724 | 5.90294E-04 | -4.86497E-04 | 4.65772E-04 |
| 5 | 4.789226 | 0.056347368 | -0.10141268 | 0.043841061 | -0.015341056 | -9.57E-05 | 0.001056949 | -1.44986E-04 |
| 6 | -5297.164 | 0.001228973 | 0.019462326 | 0.020936072 | -0.042172326 | 0.009974187 | 0.0054683 | -0.002847182 |
| 7 | 21.53665 | -0.053246348 | 0.023169965 | 0.001551422 | -0.003425878 | -0.005043537 | 0.001571644 | 9.52688E-04 |
| 8 | 2821.371 | -0.094750144 | 0.024431358 | -0.004969066 | 9.54236E-04 | -3.14192E-04 | -0.001925982 | 0.002093489 |
| 9 | 3.89262 | -0.052652546 | 0.002326726 | -0.007562298 | -0.001081351 | -1.36631E-04 | 9.47E-05 | -7.69E-05 |
| 10 | 18.67242 | -0.007259112 | -0.006850966 | 0.001464134 | -4.9712E-04 | 7.34E-05 | -2.01E-06 | -3.2E-06 |
| 11 | -0.94944 | -0.063436852 | 0.005270658 | -2.9042E-04 | 6.57E-05 | -1.74E-06 | 4.3E-07 | -2.91E-07 |
| 12 | 0.88917 | -0.017993888 | -0.007269388 | 0.001697227 | -2.12856E-04 | 1.24E-05 | 1.44E-07 | -4.07E-08 |
| 13 | -3.007E+06 | -0.098553735 | 0.020894359 | -0.00145987 | -2.53E-06 | 1.95E-06 | 2.59E-08 | 9.05E-09 |
| 14 | -30.334 | -0.068617633 | 0.011337514 | -9.67107E-04 | 3.67E-05 | 4.19E-06 | -7.18E-07 | 2.74E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.258 | mm | 0.017 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.

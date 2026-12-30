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
- half_field_deg: 40.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.258 mm at f/2, with a half field of 40.26
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.271 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.26 degrees.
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
| 1 | -9.9038E-02 | -0.006514078 | 0.003251111 | -0.005830048 | 3.23E-05 | -0.000101599 | -8.81E-05 | 2.53E-05 |
| 2 | 3.1160E-01 | 0.045454893 | -0.1904935 | 0.21317882 | -0.11356868 | 0.019150876 | 0.006175913 | -0.002306476 |
| 3 | -9.5197E+00 | 0.068745603 | -0.27129038 | 0.31207335 | -0.16151104 | 0.035450424 | 0.001723808 | -0.001802148 |
| 4 | 1.294268 | 0.059037227 | -0.19734298 | 0.14465985 | -0.043692724 | 0.000590294 | -0.000486497 | 0.000465772 |
| 5 | 4.789226 | 0.056347368 | -0.10141268 | 0.043841061 | -0.015341056 | -9.57E-05 | 0.001056949 | -0.000144986 |
| 6 | -5297.164 | 0.001228973 | 0.019462326 | 0.020936072 | -0.042172326 | 0.009974187 | 0.0054683 | -0.002847182 |
| 7 | 21.53665 | -0.053246348 | 0.023169965 | 0.001551422 | -0.003425878 | -0.005043537 | 0.001571644 | 0.000952688 |
| 8 | 2821.371 | -0.094750144 | 0.024431358 | -0.004969066 | 0.000954236 | -0.000314192 | -0.001925982 | 0.002093489 |
| 9 | 3.89262 | -0.052652546 | 0.002326726 | -0.007562298 | -0.001081351 | -0.000136631 | 9.47E-05 | -7.69E-05 |
| 10 | 18.67242 | -0.007259112 | -0.006850966 | 0.001464134 | -0.00049712 | 7.34E-05 | -2.01E-06 | -3.20E-06 |
| 11 | -9.4944E-01 | -0.063436852 | 0.005270658 | -0.00029042 | 6.57E-05 | -1.74E-06 | 4.30E-07 | -2.91E-07 |
| 12 | 8.8917E-01 | -0.017993888 | -0.007269388 | 0.001697227 | -0.000212856 | 1.24E-05 | 1.44E-07 | -4.07E-08 |
| 13 | -3.0070E+06 | -0.098553735 | 0.020894359 | -0.00145987 | -2.53E-06 | 1.95E-06 | 2.59E-08 | 9.05E-09 |
| 14 | -3.0334E+01 | -0.068617633 | 0.011337514 | -0.000967107 | 3.67E-05 | 4.19E-06 | -7.18E-07 | 2.74E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.258 | mm | 0.017 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 40.26 deg | 3.6 | mm | 0.108 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.

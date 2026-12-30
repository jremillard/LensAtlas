# Miniature camera lens, 7 elements, 4.258 mm, f/1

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
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 8 aspheric surfaces. The focal length is 4.258 mm at f/1.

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
| 9 | 5 | 0.428 | 1.6508 / 24 | element 5 |
| 10 | 10.274 | 0.225 | air |  |
| 11 | 2.251 | 0.662 | 1.5346 / 56.1 | element 6 |
| 12 | 4.046 | 0.766 | air |  |
| 13 | -856.5687 | 0.387 | 1.6355 / 24 | element 7 |
| 14 | 4.506203 | 0.264 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.099038 | -6.514078E-03 | 3.251111E-03 | -5.830048E-03 | 3.23E-05 | -1.01599E-04 | -8.81E-05 | 2.53E-05 |
| 2 | 0.3116 | 4.5454893E-02 | -1.904935E-01 | 2.1317882E-01 | -1.1356868E-01 | 1.9150876E-02 | 6.175913E-03 | -2.306476E-03 |
| 3 | -9.5197 | 6.8745603E-02 | -2.7129038E-01 | 3.1207335E-01 | -1.6151104E-01 | 3.5450424E-02 | 1.723808E-03 | -1.802148E-03 |
| 4 | 1.294268 | 5.9037227E-02 | -1.9734298E-01 | 1.4465985E-01 | -4.3692724E-02 | 5.90294E-04 | -4.86497E-04 | 4.65772E-04 |
| 5 | 4.789226 | 5.6347368E-02 | -1.0141268E-01 | 4.3841061E-02 | -1.5341056E-02 | -9.57E-05 | 1.056949E-03 | -1.44986E-04 |
| 6 | -5297.164 | 1.228973E-03 | 1.9462326E-02 | 2.0936072E-02 | -4.2172326E-02 | 9.974187E-03 | 5.4683E-03 | -2.847182E-03 |
| 7 | 21.53665 | -5.3246348E-02 | 2.3169965E-02 | 1.551422E-03 | -3.425878E-03 | -5.043537E-03 | 1.571644E-03 | 9.52688E-04 |
| 8 | 2821.371 | -9.4750144E-02 | 2.4431358E-02 | -4.969066E-03 | 9.54236E-04 | -3E-04 | 0 | 0 |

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

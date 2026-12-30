# Projection lens with plastic aspheres, 53 degrees

- lens: US7310188B2/example-2
- source: US7310188B2
- example: Example 2, table 2 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a front projector, telecentric toward the display. Two of its lenses are plastic
with aspheric faces. By Fujinon Corporation, from the patent "Projection lens and projection type
display device using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives all lengths for a focal length of 1. They count as mm here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use an entrance pupil of 0.4 mm
  for drawings.
- Half field: 26.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1328 | 0.1233 | 1.5502 / 58 | element 1 |
| 2 | 1.0733 | 0.2381 | air |  |
| 3 | 2.2562 | 0.1503 | 1.51007 / 56.2 | element 2, asphere |
| 4 | 1.151 | 1.851 | air | asphere |
| 5 | 9.0597 | 0.3921 | 1.835 / 44.5 | element 3 |
| 6 | -3.6828 | 0.7895 | air |  |
| 7 | infinity | 1.9876 | air | mask |
| 8 | -92.0667 | 0.1537 | 1.51007 / 56.2 | element 4, asphere |
| 9 | -3.9055 | 0.1995 | air | asphere |
| 10 | -2.5272 | 0.0498 | 1.77164 / 26.4 | element 5 |
| 11 | 1.6638 | 0.4407 | 1.83498 / 44.5 | cemented, element 6 |
| 12 | -2.4943 | 0.1135 | air |  |
| 13 | infinity | 1.1026 | air | mask |
| 14 | 4.6424 | 0.3471 | 1.69408 / 56.8 | element 7 |
| 15 | -3.9228 | 0.5699 | air |  |
| 16 | infinity | 1.2088 | 1.51633 / 64.1 |  |
| 17 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.281E-01 | -2.1719E-01 | 1.9809E-01 | -1.0039E-01 | 0 |
| 4 | 0 | 3.6669E-02 | -3.4079E-01 | 2.3257E-01 | -1.809E-01 | 0 |
| 8 | 0 | 2.6684E-01 | -3.4575E-02 | 1.4737E+00 | -2.6482E+00 | 2.123E+00 |
| 9 | 0 | 2.9253E-01 | 1.4564E-01 | 7.7288E-01 | -8.7913E-01 | 8.7415E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Example 2, table 2 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.012 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- The focus for a far object lies 0.0090 in front of the last surface. For a screen about 111 focal
  lengths away it lies on it, so the lens was calculated for a screen at such a distance.
- With a stop at surface 8 and a pupil of 0.32, beams over the whole field meet within 0.00021
  (rms).
- Masks (light stops) stand at surfaces 7 and 13.
- The table was read by an AI from the text of the patent and traced before it was taken.

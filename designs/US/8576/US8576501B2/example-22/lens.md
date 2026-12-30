# Optical disc lens or collimator, 7 elements, 1.073 mm, f/4.03

- lens: US8576501B2/example-22
- source: US8576501B2
- example: Example 22, in text.md
- type: optical disc lens or collimator
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.073
- f_number: 4.03
- half_field_deg: 98.25
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Wide-angle optical
system, image pickup lens device, monitor camera, and digital apparatus". It has 7 elements and 11
aspheric surfaces. The focal length is 1.073 mm at f/4.03, with a half field of 98.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 98.252 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.515 | 0.9 | 1.83481 / 42.72 | element 1 |
| 2 | 2.349 | 2.056 | air |  |
| 3 | -6.196 | 1.009 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 1.576 | 0.569 | air | asphere |
| 5 | 2.751 | 1.971 | 1.632 / 23.41 | element 3, asphere |
| 6 | -39.794 | 0.208 | air | asphere |
| 7 | 38.176 | 1.053 | 1.53048 / 55.72 | element 4, asphere |
| 8 | -1.126 | 0 | air | asphere |
| 9 | infinity | 0.322 | air | stop |
| 10 | -5.579 | 1.053 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -1.113 | 0.1 | air | asphere |
| 12 | -1.122 | 1.032 | 1.632 / 23.41 | element 6, asphere |
| 13 | 12.081 | 0.1 | air | asphere |
| 14 | 3.788 | 1.111 | 1.53048 / 55.72 | element 7, asphere |
| 15 | -11.37 | 0.4 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -5.4 | 2.0043E-02 | -7.8511E-03 | 1.1954E-03 | -6.7479E-05 |
| 4 | -1.3637 | 9.6625E-02 | -6.0707E-02 | 7.6455E-03 | 2.5856E-03 |
| 5 | 0 | 1.4884E-02 | -1.4574E-02 | 5.3641E-03 | 0 |
| 6 | 0 | 1.1058E-01 | 4.8626E-02 | 2.7054E-02 | 0 |
| 7 | 0 | 6.9286E-02 | -5.3877E-03 | -1.9094E-02 | -5.5597E-02 |
| 8 | 0 | 2.3802E-01 | -2.6201E-01 | 2.0775E-01 | 1.9167E-01 |
| 10 | 0 | 2.0877E-01 | -4.5908E-01 | 1.2497E-01 | 2.0095E-01 |
| 11 | -2 | -2.7392E-01 | 2.3718E-01 | -5.7976E-02 | -7.8424E-02 |
| 12 | 0 | -1.7291E-01 | 6.1696E-01 | -2.8678E-01 | 1.0266E-02 |
| 13 | 0 | -4.5045E-02 | 1.0183E-01 | -9.3934E-03 | -9.652E-03 |
| 14 | 0 | -3.2399E-02 | 2.2703E-03 | 4.0425E-03 | -6.0866E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.073 | mm | 0.006 | printed | lens table of Example 22 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.833 | mm | 0.006 | printed | lens table of Example 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

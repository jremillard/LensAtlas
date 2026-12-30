# Optical disc lens or collimator, 4 elements, 5.65 mm, f/3.2

- lens: US8315000B2/example-7
- source: US8315000B2
- example: Example 7, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.65
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal
length is 5.65 mm at f/3.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.13 | air | stop |
| 2 | 31.348 | 1.11 | 1.497 / 81.6 | element 1, asphere |
| 3 | -2.513 | 0.12 | air | asphere |
| 4 | 2.821 | 0.52 | 1.92286 / 18.9 | element 2, asphere |
| 5 | 1.887 | 0.76 | air | asphere |
| 6 | -7.997 | 2.18 | 1.492 / 58 | element 3, asphere |
| 7 | -1.463 | 0.1 | air | asphere |
| 8 | 8.202 | 1.01 | 1.571 / 34 | element 4, asphere |
| 9 | 1.431 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 1.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 3.60586 | -2.3942E-02 | -9.08604E-03 | 4.94773E-03 | -2.42591E-03 | 0 |
| 3 | 0.796499 | 3.44276E-03 | 4.91423E-03 | -7.35909E-04 | -3.91625E-04 | 0 |
| 4 | -1.16292 | -2.66997E-02 | 1.33778E-02 | -2.16304E-03 | 1.1788E-05 | 0 |
| 5 | -2.74175 | -8.69543E-03 | 7.61202E-03 | 3.65857E-04 | -4.16583E-04 | 0 |
| 6 | 13.4604 | 1.74964E-02 | -3.6024E-03 | 2.58496E-03 | -2.16375E-04 | 0 |
| 7 | -3.30935 | -2.3416E-02 | 5.24974E-03 | -3.93672E-04 | 1.5204E-05 | 8.511E-06 |
| 8 | 6.21112 | -4.81274E-02 | 8.12398E-03 | -9.36988E-04 | 5.2209E-05 | -2.099E-06 |
| 9 | -5.04126 | -2.65176E-02 | 4.30754E-03 | -5.63264E-04 | 3.8443E-05 | -1.161E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.03 | mm | 0.0085 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

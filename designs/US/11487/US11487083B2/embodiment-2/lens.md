# Wide-angle lens, 5 elements, 1.655 mm, f/2.23

- lens: US11487083B2/embodiment-2
- source: US11487083B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.655
- f_number: 2.23
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 1.655 mm at f/2.23, with a half field of 59.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.869 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.664 | 0.511 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 2.458 | 0.353 | air | asphere |
| 3 | 4.622 | 0.819 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -0.86 | 0.06 | air | asphere |
| 5 | -45.412 | 0.21 | 1.661 / 20.53 | element 3, asphere |
| 6 | 4.321 | 0.129 | air | asphere |
| 7 | -1.852 | 0.986 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -0.921 | 0.096 | air | asphere |
| 9 | 1.161 | 0.417 | 1.661 / 20.53 | element 5, asphere |
| 10 | 0.659 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 4.776E-01 | -4.1305E-01 | 2.9135E-01 | -5.2598E-02 | -3.1712E-02 | 0 | 0 | 0 | 0 |
| 2 | -21.749 | 8.0383E-01 | -4.959E-01 | 6.2765E+00 | -5.2384E+01 | 2.3441E+02 | -5.5384E+02 | 6.8705E+02 | -3.584E+02 | 0 |
| 3 | -27.567 | 1.3146E-01 | -3.0585E-01 | -3.891E-01 | 9.6675E-01 | -1.3692E+01 | 0 | 0 | 0 | 0 |
| 4 | -0.017935 | -1.2704E-01 | -1.4089E+00 | 5.679E+00 | -1.5187E+01 | 6.1099E+00 | 3.1359E+01 | -4.8394E+01 | 0 | 0 |
| 5 | -14.842 | -4.1856E-01 | -1.4389E+00 | 4.9425E+00 | -1.5445E+01 | 4.2721E+01 | -9.8345E+01 | 9.6658E+01 | 0 | 0 |
| 6 | -10.128 | -2.824E-02 | -1.1529E+00 | 2.9483E+00 | -4.1003E+00 | 3.0501E+00 | -1.2891E+00 | 4.6408E-01 | 0 | 0 |
| 7 | 5.875 | 3.1779E-01 | -8.9257E-01 | 1.2423E+00 | -9.2386E-01 | 2.8081E-01 | 0 | 0 | 0 | 0 |
| 8 | -1.4159 | 4.3818E-01 | -1.396E+00 | 2.6727E+00 | -3.1618E+00 | 2.1179E+00 | -6.0754E-01 | -3.85E-02 | 4.1624E-02 | 0 |
| 9 | -4.2398 | -9.8174E-02 | -4.2627E-01 | 8.0989E-01 | -8.3405E-01 | 4.5136E-01 | -1.1805E-01 | 1.1848E-02 | 0 | 0 |
| 10 | -3.1422 | -1.524E-01 | -3.1883E-02 | 1.8714E-01 | -2.2689E-01 | 1.5197E-01 | -6.2021E-02 | 1.5304E-02 | -2.1003E-03 | 1.2339E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.655 | mm | 0.00662 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.

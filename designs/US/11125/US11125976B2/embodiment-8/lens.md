# Wide-angle lens, 4 elements, 1.11 mm, f/2.04

- lens: US11125976B2/embodiment-8
- source: US11125976B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 2.04
- half_field_deg: 63
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system comprising
four lenses of −−+−, +−+−, +++− or −++− refractive powers, image capturing unit and electronic
device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.11 mm at f/2.04, with a
half field of 63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.418 | 0.291 | 1.545 / 56.1 | element 1, asphere |
| 2 | -2.891 | 0.313 | air | asphere |
| 3 | infinity | 0.09 | air | stop |
| 4 | -7.421 | 0.383 | 1.534 / 55.9 | element 2, asphere |
| 5 | -1.032 | 0.03 | air | asphere |
| 6 | infinity | 0.038 | air |  |
| 7 | 56.733 | 0.634 | 1.534 / 55.9 | element 3, asphere |
| 8 | -0.525 | 0.03 | air | asphere |
| 9 | 1.804 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.512 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -35.442 | 4.5739E-01 | -5.1516E-01 | -2.6197E-02 | 1.2979E+00 | -1.9388E+00 | 1.2073E+00 | -2.7936E-01 |
| 2 | -13.222 | 2.2457E+00 | -9.3603E+00 | 2.4008E+01 | -2.8996E+00 | -1.3971E+02 | 3.0632E+02 | -2.0667E+02 |
| 4 | 57.105 | -1.2382E+00 | 1.9293E+01 | -6.1358E+02 | 8.2032E+03 | -5.9296E+04 | 1.6889E+05 | 0 |
| 5 | -0.75277 | 1.7265E+00 | -4.1582E+01 | 4.3844E+02 | -3.2631E+03 | 1.4713E+04 | -3.6721E+04 | 3.842E+04 |
| 7 | 90 | 2.224E+00 | -1.9767E+01 | 1.1101E+02 | -4.0551E+02 | 8.8443E+02 | -1.012E+03 | 4.6718E+02 |
| 8 | -3.8207 | 7.3711E-01 | -1.3319E+01 | 8.0746E+01 | -2.8887E+02 | 6.3147E+02 | -7.9607E+02 | 4.5232E+02 |
| 9 | -25.227 | 5.9303E-01 | -1.7387E+01 | 7.7737E+01 | -2.0447E+02 | 2.833E+02 | -1.522E+02 | 0 |
| 10 | -2.7518 | -1.4458E+00 | 2.5002E+00 | -2.9337E+00 | 1.4427E+00 | 5.4619E-01 | -8.5798E-01 | 2.5131E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

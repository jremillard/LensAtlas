# Miniature camera lens, 4 elements, 8.61 mm, f/2.05

- lens: US12571995B2/embodiment-11
- source: US12571995B2
- example: Embodiment 11, TABLE-US-00040 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.61
- f_number: 2.05
- half_field_deg: 13.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 4 elements and 9 aspheric surfaces. The focal
length is 8.61 mm at f/2.05, with a half field of 13.1 degrees.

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
- Half field: 13.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.016 | air | stop, asphere |
| 2 | 2.5572 | 1.74 | 1.545 / 56.1 | element 1, asphere |
| 3 | -6.267 | 0.06 | air | asphere |
| 4 | 6.6955 | 0.411 | 1.614 / 25.6 | element 2, asphere |
| 5 | 1.85 | 1 | air | asphere |
| 6 | infinity | 0.1 | 1.517 / 64.2 |  |
| 7 | infinity | 1.534 | air |  |
| 8 | infinity | 0.527 | air |  |
| 9 | -8.1587 | 0.622 | 1.686 / 18.4 | element 3, asphere |
| 10 | -4.9749 | 0.032 | air | asphere |
| 11 | -4.2307 | 0.33 | 1.544 / 56 | element 4, asphere |
| 12 | -22.1953 | 0.492 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A1 | A2 | A3 | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.995793E-05 | -9.617386E-04 | 1.560573E-04 | 1.321483E-03 | -1.829376E-03 | 1.153006E-03 | -5.355816E-04 |
| 2 | -4.827283 | 0 | 0 | 0 | 3.5251024E-02 | 0 | -6.78949694E-03 | 0 |
| 3 | -14.44012 | 0 | 0 | 0 | 3.55385205E-03 | 0 | -1.32612828E-05 | 0 |
| 4 | 5.480658 | 0 | 0 | 0 | -7.24137494E-02 | 0 | 3.21869933E-02 | 0 |
| 5 | -7.062648 | 0 | 0 | 0 | 4.06007344E-02 | 0 | -5.07536103E-02 | 0 |
| 9 | -13.16745 | 0 | 0 | 0 | -9.22991357E-02 | 0 | 1.52611941E-01 | 0 |
| 10 | 2.346047 | 0 | 0 | 0 | -2.71744213E-01 | 0 | 7.35950641E-01 | 0 |
| 11 | 4.79861 | 0 | 0 | 0 | -2.76512584E-01 | 0 | 9.03636164E-01 | 0 |
| 12 | 25.61551 | 0 | 0 | 0 | -8.64642741E-03 | 0 | -3.22885328E-03 | 0 |

| surface | A8 | A9 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.007424E-04 | -5.130121E-05 | 6.439034E-06 | 0 | 0 | 0 | 0 |
| 2 | 1.64367185E-03 | 0 | -2.40218423E-04 | 1.66899294E-05 | -2.96813217E-07 | 0 | 0 |
| 3 | 4.78684635E-04 | 0 | -3.37133992E-04 | 8.42440575E-05 | -7.34014649E-06 | 0 | 0 |
| 4 | -7.19120725E-03 | 0 | 2.54164144E-04 | 2.59090775E-04 | -4.08803611E-05 | 0 | 0 |
| 5 | 6.23952212E-02 | 0 | -3.91043729E-02 | 1.34119123E-02 | -1.84289978E-03 | 0 | 0 |
| 9 | -4.52698538E-01 | 0 | 7.74339054E-01 | -8.31780968E-01 | 5.60231917E-01 | -2.27570879E-01 | 5.02161382E-02 |
| 10 | -1.2993518E+00 | 0 | 1.38944957E+00 | -9.42161701E-01 | 4.07855773E-01 | -1.08856976E-01 | 1.61281967E-02 |
| 11 | -1.60635514E+00 | 0 | 1.72965158E+00 | -1.19222448E+00 | 5.32559369E-01 | -1.49706384E-01 | 2.40494707E-02 |
| 12 | -3.82288349E-03 | 0 | -6.68384215E-04 | 3.71802041E-03 | -2.60561066E-03 | 8.58241028E-04 | -1.4270437E-04 |

| surface | A20 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 9 | -4.53662144E-03 |
| 10 | -9.90719176E-04 |
| 11 | -1.67392674E-03 |
| 12 | 9.75576397E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.61 | mm | 0.0344 | printed | TABLE-US-00040 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00040 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.3 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.21 | mm | 0.138 | printed | TABLE-US-00040 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.67 | mm | 0.0774 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.

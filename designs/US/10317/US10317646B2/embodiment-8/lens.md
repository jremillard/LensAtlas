# Wide-angle lens, 6 elements, 1.74 mm, f/2.4

- lens: US10317646B2/embodiment-8
- source: US10317646B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.74
- f_number: 2.4
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging module, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.74 mm at f/2.4, with a half field of 60.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 0.263 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.052 | 0.468 | air | asphere |
| 3 | infinity | -0.105 | air |  |
| 4 | 0.99 | 0.327 | 1.584 / 28.2 | element 2, asphere |
| 5 | 1.419 | 0.248 | air | asphere |
| 6 | infinity | -0.008 | air | stop |
| 7 | 4.522 | 0.47 | 1.545 / 56.1 | element 3, asphere |
| 8 | -1.64 | 0.154 | air | asphere |
| 9 | 5.111 | 0.592 | 1.545 / 56.1 | element 4, asphere |
| 10 | -1.084 | 0.107 | air | asphere |
| 11 | -0.523 | 0.271 | 1.66 / 20.4 | element 5, asphere |
| 12 | -1.007 | 0.269 | air | asphere |
| 13 | 1.264 | 0.824 | 1.544 / 56 | element 6, asphere |
| 14 | 1.331 | 0.5 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -45 | 1.2786E-01 | -6.9746E-02 | 5.6253E-02 | -3.0947E-02 | 1.0877E-02 | -1.75E-03 | 0 |
| 2 | 0.085974 | -7.6534E-02 | -3.7181E-01 | 2.1214E+00 | -5.355E+00 | 7.205E+00 | -3.9E+00 | 0 |
| 4 | -1.2632 | -1.5712E-01 | -2.456E-01 | 5.7991E-01 | 8.8239E-01 | -2.3102E+00 | 0 | 0 |
| 5 | -25.223 | 1.2321E+00 | -6.1114E+00 | 3.3964E+01 | -1.0067E+02 | 1.4953E+02 | 0 | 0 |
| 7 | -46.718 | -1.3727E-02 | 1.7191E-01 | -2.2111E+00 | 7.7604E+00 | -7.6453E+00 | 0 | 0 |
| 8 | 0.0070345 | -6.5908E-01 | 6.7266E-01 | -1.686E+00 | 5.7576E-01 | 5.9802E-01 | 0 | 0 |
| 9 | -25.818 | -5.108E-01 | -7.9304E-03 | 1.7879E+00 | -6.1541E+00 | 7.8265E+00 | -4.462E+00 | 0 |
| 10 | -1.0458 | 2.3786E-01 | -1.116E+00 | 4.1145E+00 | -1.3464E+01 | 1.8282E+01 | -8.4487E+00 | 0 |
| 11 | -1.2922 | 1.5412E+00 | -4.2827E+00 | 1.112E+01 | -2.5472E+01 | 3.0068E+01 | -1.3076E+01 | 0 |
| 12 | -7.9927 | -1.1497E-01 | 1.1913E+00 | -2.6942E+00 | 2.871E+00 | -1.5945E+00 | 4.4821E-01 | -5.193E-02 |
| 13 | -2.7647 | -3.4006E-01 | 3.6701E-01 | -3.1573E-01 | 1.7068E-01 | -5.2156E-02 | 8.3338E-03 | -5.4489E-04 |
| 14 | -0.67508 | -2.6766E-01 | 1.4929E-01 | -7.8417E-02 | 2.7235E-02 | -6.0454E-03 | 7.7582E-04 | -4.3836E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.00696 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.38 | mm | 0.035 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.12 | mm | 0.017 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.64 | mm | 0.0691 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.

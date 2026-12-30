# Miniature camera lens, 6 elements, 4.044 mm, f/2

- lens: US10739563B2/embodiment-2
- source: US10739563B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.044
- f_number: 2
- half_field_deg: 40.975
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.044 mm at f/2, with a half field of
40.975 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.256 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.975 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.924 | 0.256 | 1.6828 / 56.3 | element 1, asphere |
| 2 | 2.014 | 0.084 | air | asphere |
| 3 | 2 | 0.465 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.435 | 0.344 | air | asphere |
| 5 | 166.979 | 0.206 | 2.0959 / 22 | element 3, asphere |
| 6 | 166.872 | 0.294 | air | asphere |
| 7 | -2.856 | 0.581 | 1.53 / 69.19 | element 4, asphere |
| 8 | -1.464 | 0.048 | air | asphere |
| 9 | -1.77 | 0.271 | 1.614 / 25.6 | element 5, asphere |
| 10 | -8.674 | 0.164 | air | asphere |
| 11 | 1.46 | 1.178 | 1.537 / 41.22 | element 6, asphere |
| 12 | 1.715539 | 0.677 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.656 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.49814 | -1.2852874E-02 | 4.389838E-03 | -1.1542203E-02 | 1.3514088E-02 | -9.959047E-03 | 2.844214E-03 | -7.75453E-04 |
| 2 | -0.075812 | -4.2445913E-02 | 7.09603E-05 | 8.359929E-03 | -3.608666E-03 | -1.496663E-02 | 7.404718E-03 | -1.553431E-03 |
| 3 | -4.6171 | 1.7288938E-02 | -3.6825854E-02 | 2.63155E-03 | 3.573633E-02 | -7.3100279E-02 | 3.2465233E-02 | -3.363883E-03 |
| 4 | 14.174 | -3.5738655E-02 | -3.6331671E-02 | -4.1145417E-02 | 5.9556087E-02 | -6.6338017E-02 | 2.8279306E-02 | -1.235391E-03 |
| 5 | -2441000 | -7.2583706E-02 | -2.7341837E-02 | -5.837098E-02 | -8.08837E-03 | 2.7557339E-02 | 3.758393E-03 | -1.961905E-03 |
| 6 | 13836 | -5.4714326E-02 | 3.5597408E-02 | -1.4079772E-01 | 1.5375915E-01 | -8.6579874E-02 | 2.1078863E-02 | -1.92599E-04 |
| 7 | 3.0803 | -3.4372643E-02 | 5.9141411E-02 | 7.7997664E-02 | -5.6807699E-02 | -1.2493167E-02 | 2.0306076E-02 | -4.436774E-03 |
| 8 | -0.33582 | 7.729826E-03 | -3.3705372E-02 | 6.276003E-02 | -3.6303177E-02 | 1.8230264E-02 | -2.842199E-03 | 1.36228E-07 |
| 9 | -12.075 | 2.1611728E-02 | -2.0175167E-01 | 3.6136588E-01 | -4.3063312E-01 | 3.018307E-01 | -1.1166349E-01 | 1.6778878E-02 |
| 10 | -0.17805 | -1.6440848E-01 | 2.3678271E-01 | -2.574559E-01 | 1.7148081E-01 | -6.3698791E-02 | 1.24E-02 | -9.9E-04 |
| 11 | -9.8903 | -1.6440848E-01 | 3.1076595E-02 | -2.277118E-03 | -2.72477E-04 | 1.44E-05 | 7.67E-06 | -7.13E-07 |
| 12 | -3.4608 | -1.0692622E-01 | 1.6569487E-02 | -2.982453E-03 | 3.16586E-04 | -1.77E-05 | 4.2E-07 | -2.89E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.044 | mm | 0.0162 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.16440848), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.

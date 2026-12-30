# Miniature camera lens, 6 elements, 4.264 mm, f/2

- lens: US10554911B2/embodiment-2
- source: US10554911B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.264
- f_number: 2
- half_field_deg: 39.475
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.264 mm at f/2, with a half field of
39.475 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.306 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.886 | 0.342 | 2.0888 / 56.3 | element 1, asphere |
| 2 | 2.309 | 0.275 | air | asphere |
| 3 | 4.588 | 0.485 | 1.4978 / 56.8 | element 2, asphere |
| 4 | 15.04 | 0.24 | air | asphere |
| 5 | 9942.82 | 0.256 | 1.69 / 20.56 | element 3, asphere |
| 6 | 9944.355 | 0.231 | air | asphere |
| 7 | -2.734 | 0.426 | 2.0622 / 56.88 | element 4, asphere |
| 8 | -1.897 | 0.078 | air | asphere |
| 9 | -1.804 | 0.258 | 1.6118 / 25.6 | element 5, asphere |
| 10 | -5.52 | 0.317 | air | asphere |
| 11 | 2.2 | 0.805 | 1.5088 / 33.19 | element 6, asphere |
| 12 | 2.434761 | 0.757 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.742 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.49589 | -8.849025E-03 | 7.172509E-03 | -1.2564608E-02 | 1.1584614E-02 | -8.506016E-03 | 2.294231E-03 | -5.23952E-04 |
| 2 | 0.88542 | -3.46921E-03 | 2.67069E-04 | 4.441779E-03 | -2.842966E-03 | -1.2009454E-02 | 7.020315E-03 | -1.156761E-03 |
| 3 | -20.209 | 2.0295673E-02 | -2.450289E-02 | 7.111147E-03 | 3.2386362E-02 | -6.5973131E-02 | 2.9149158E-02 | -1.630414E-03 |
| 4 | 19.732 | -3.4945837E-02 | -2.2731147E-02 | -4.1913134E-02 | 6.1490149E-02 | -6.8907055E-02 | 2.7600853E-02 | -1.282948E-03 |
| 5 | -5910600000000000000000000000000000000000 | -5.548951E-02 | -3.9424031E-02 | -6.3071427E-02 | -4.079637E-03 | 2.78766E-02 | 2.440314E-03 | -2.686527E-03 |
| 6 | 57974000 | -2.7141258E-02 | 4.7308296E-02 | -1.4574465E-01 | 1.5299508E-01 | -8.6876842E-02 | 2.2436831E-02 | 2.4383E-04 |
| 7 | 3.1232 | -3.1390062E-02 | 4.599055E-02 | 7.238126E-02 | -5.6931867E-02 | -1.1075875E-02 | 2.0879023E-02 | -4.067676E-03 |
| 8 | -0.34907 | 1.8615386E-02 | -4.1407843E-02 | 5.8559491E-02 | -3.6255355E-02 | 1.5310336E-02 | -2.484664E-03 | 1.00595E-06 |
| 9 | -10.017 | 5.7619706E-02 | -2.1412436E-01 | 3.6676091E-01 | -4.372628E-01 | 3.051574E-01 | -1.0987536E-01 | 1.5684015E-02 |
| 10 | -216.21 | -1.5334274E-01 | 2.4749036E-01 | -2.6152502E-01 | 1.7090366E-01 | -6.3627393E-02 | 1.23E-02 | -9.7E-04 |
| 11 | -16.864 | -1.5334274E-01 | 3.0873491E-02 | -2.217249E-03 | -2.79403E-04 | 1.39E-05 | 7.47E-06 | -6.7E-07 |
| 12 | -8.2883 | -1.0216378E-01 | 1.6267978E-02 | -2.968541E-03 | 3.2627E-04 | -1.69E-05 | 3.74E-07 | -1.56E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.264 | mm | 0.0171 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15334274), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.

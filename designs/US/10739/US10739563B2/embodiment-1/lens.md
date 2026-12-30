# Miniature camera lens, 6 elements, 4.216 mm, f/2

- lens: US10739563B2/embodiment-1
- source: US10739563B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.216
- f_number: 2
- half_field_deg: 39.795
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.216 mm at f/2, with a half field of
39.795 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.795 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.86 | 0.392 | 1.6835 / 56.3 | element 1, asphere |
| 2 | 2.265 | 0.173 | air | asphere |
| 3 | 2.458 | 0.423 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.417 | 0.341 | air | asphere |
| 5 | -667.122 | 0.219 | 1.7184 / 20 | element 3, asphere |
| 6 | -667.212 | 0.23 | air | asphere |
| 7 | -2.829 | 0.562 | 1.53 / 64.38 | element 4, asphere |
| 8 | -1.476 | 0.049 | air | asphere |
| 9 | -1.835 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -8.725 | 0.194 | air | asphere |
| 11 | 1.583 | 1.202 | 1.51 / 40.97 | element 6, asphere |
| 12 | 1.806 | 0.641 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.48727 | -1.5679677E-02 | 8.019264E-03 | -1.1444014E-02 | 1.3155618E-02 | -9.953527E-03 | 3.15696E-03 | -3.02371E-04 |
| 2 | 0.26592 | -3.16668E-02 | -1.60131E-04 | 8.476501E-03 | -2.10839E-03 | -1.3744816E-02 | 7.935942E-03 | -1.589144E-03 |
| 3 | -6.7831 | 3.845432E-03 | -4.3372882E-02 | 3.964458E-03 | 3.5883338E-02 | -7.3211948E-02 | 3.2979293E-02 | -2.527473E-03 |
| 4 | 11.818 | -5.0518486E-02 | -3.4895198E-02 | -3.7502056E-02 | 5.9488189E-02 | -6.7070625E-02 | 2.7950604E-02 | -1.16542E-03 |
| 5 | 51598 | -8.2283565E-02 | -3.5557998E-02 | -6.193705E-02 | -8.103568E-03 | 2.7708723E-02 | 3.729323E-03 | -2.099883E-03 |
| 6 | 140730 | -5.2563099E-02 | 3.7026639E-02 | -1.4111746E-01 | 1.5319543E-01 | -8.6849827E-02 | 2.1103861E-02 | -6.77618E-05 |
| 7 | 3.1788 | -4.241634E-02 | 5.5766685E-02 | 7.6913687E-02 | -5.6560074E-02 | -1.2112734E-02 | 2.0566033E-02 | -4.38485E-03 |
| 8 | -0.31173 | 6.656439E-03 | -3.5174691E-02 | 6.2352111E-02 | -3.6407699E-02 | 1.8144165E-02 | -2.919622E-03 | -6.3627E-05 |
| 9 | -10.666 | 1.6462635E-02 | -2.0114366E-01 | 3.6210486E-01 | -4.3047879E-01 | 3.0186005E-01 | -1.1170221E-01 | 1.672567E-02 |
| 10 | 2.9938 | -1.6542439E-01 | 2.3624462E-01 | -2.574593E-01 | 1.7146653E-01 | -6.3700031E-02 | 1.24E-02 | -9.9E-04 |
| 11 | -11.945 | -1.6542439E-01 | 3.1224405E-02 | -2.289228E-03 | -2.73283E-04 | 1.44E-05 | 7.67E-06 | -7.17E-07 |
| 12 | -3.5884 | -1.0595481E-01 | 1.6450328E-02 | -2.986962E-03 | 3.17886E-04 | -1.76E-05 | 4.15E-07 | -3.65E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.216 | mm | 0.0169 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.16542439), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.

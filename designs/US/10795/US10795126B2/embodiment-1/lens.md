# Miniature camera lens, 6 elements, 4.142 mm, f/2

- lens: US10795126B2/embodiment-1
- source: US10795126B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.142
- f_number: 2
- half_field_deg: 40.295
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.142 mm at f/2, with a half field of
40.295 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.269 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.295 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.836 | 0.319 | 1.546 / 56.3 | element 1, asphere |
| 2 | 1.904 | 0.092 | air | asphere |
| 3 | 2.158 | 0.541 | 1.514 / 56.8 | element 2, asphere |
| 4 | 8.334 | 0.299 | air | asphere |
| 5 | 8.817 | 0.217 | 1.5591 / 20.87 | element 3, asphere |
| 6 | 8.741 | 0.266 | air | asphere |
| 7 | -3.059 | 0.511 | 1.6902 / 63.11 | element 4, asphere |
| 8 | -1.65 | 0.079 | air | asphere |
| 9 | -1.49 | 0.401 | 1.7097 / 25.6 | element 5, asphere |
| 10 | -3.692 | 0.24 | air | asphere |
| 11 | 1.343 | 0.732 | 1.7102 / 37.21 | element 6, asphere |
| 12 | 1.302 | 0.811 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.20249 | -1.5428041E-02 | -1.78949E-04 | -1.3656701E-02 | 1.435584E-02 | -9.195672E-03 | 2.907094E-03 | -1.579928E-03 |
| 2 | -0.52186 | -3.6923944E-02 | -2.364246E-03 | 8.53028E-04 | -4.370303E-03 | -1.038992E-02 | 5.71986E-03 | -3.339029E-03 |
| 3 | -5.9898 | 3.455953E-02 | -4.0884978E-02 | 9.92382E-04 | 3.631245E-02 | -6.5131128E-02 | 2.9770727E-02 | -6.519331E-03 |
| 4 | 34.622 | -4.2647448E-02 | -3.0153857E-02 | -3.0103765E-02 | 5.3949256E-02 | -6.1721515E-02 | 2.4287835E-02 | -1.58156E-03 |
| 5 | -87.497 | -8.4310139E-02 | -4.1277888E-02 | -5.40273E-02 | -5.469578E-03 | 2.6435228E-02 | 3.596693E-03 | -2.194452E-03 |
| 6 | -33.549 | -5.5510892E-02 | 4.1927937E-02 | -1.4075264E-01 | 1.5079858E-01 | -8.7599637E-02 | 2.0718678E-02 | 6.93048E-04 |
| 7 | 3.9999 | -3.0829924E-02 | 3.77289E-02 | 6.8611789E-02 | -5.6649766E-02 | -1.1476166E-02 | 2.1779831E-02 | -4.409714E-03 |
| 8 | -0.35152 | 1.2966801E-02 | -3.5469947E-02 | 5.44008E-02 | -3.7539066E-02 | 1.5999377E-02 | -2.388634E-03 | 3.37759E-04 |
| 9 | -6.9365 | 1.2000459E-02 | -1.8684903E-01 | 3.6548112E-01 | -4.3554324E-01 | 3.0329521E-01 | -1.1065139E-01 | 1.6045737E-02 |
| 10 | -4.021 | -1.5259646E-01 | 2.441566E-01 | -2.5744355E-01 | 1.7092834E-01 | -6.3920236E-02 | 1.23E-02 | -9.61E-04 |
| 11 | -7.303 | -1.5259646E-01 | 3.0167585E-02 | -2.065044E-03 | -2.62194E-04 | 1.37E-05 | 7.15E-06 | -6.96E-07 |
| 12 | -5.5013 | -1.1244939E-01 | 1.7101392E-02 | -2.925497E-03 | 3.05254E-04 | -1.7E-05 | 4.24E-07 | -1.09E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.142 | mm | 0.0166 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15259646), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.

# Miniature camera lens, 5 elements, 1.515 mm, f/2.23

- lens: US12158563B2/embodiment-2
- source: US12158563B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.515
- f_number: 2.23
- half_field_deg: 56.1
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 1.515 mm at f/2.23, with a half field
of 56.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.344 behind surface 2, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.328 | 0.281 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -10.31 | 0.405 | air | asphere |
| 3 | -1.821 | 0.354 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -0.897 | 0.055 | air | asphere |
| 5 | 1.908 | 0.19 | 1.661 / 20.53 | element 3, asphere |
| 6 | 1.122 | 0.13 | air | asphere |
| 7 | -4.268 | 1.047 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -0.558 | 0.043 | air | asphere |
| 9 | 1.444 | 0.3 | 1.661 / 20.53 | element 5, asphere |
| 10 | 0.626 | 0.45 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.423 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.105 | 4.6195E-01 | -7.2376E-01 | 1.0279E+00 | -1.0242E+00 | 6.5258E-01 | -2.394E-01 | 3.2909E-02 |
| 2 | 50.643 | 6.7589E-01 | -1.9827E+00 | 4.6932E+00 | -7.6633E+00 | 7.7241E+00 | -4.4163E+00 | 1.0961E+00 |
| 3 | 9.9117 | 3.4821E-01 | -3.1397E+01 | 1.0118E+03 | -1.9452E+04 | 2.2918E+05 | -1.6219E+06 | 6.3875E+06 |
| 4 | -0.25546 | -1.1158E+00 | 6.0624E+00 | 1.3922E+02 | -3.1251E+03 | 3.012E+04 | -1.6469E+05 | 5.2585E+05 |
| 5 | 3.867 | -2.4987E+00 | 1.7018E+01 | -1.018E+02 | 4.5246E+02 | -1.373E+03 | 2.7298E+03 | -3.4039E+03 |
| 6 | -14.333 | -3.9291E-01 | 1.7177E+00 | -7.5755E+00 | 2.5753E+01 | -5.8343E+01 | 8.5928E+01 | -8.0363E+01 |
| 7 | 7.77 | 3.4689E-01 | 1.1563E-01 | -2.9537E+00 | 1.0181E+01 | -1.9277E+01 | 2.3644E+01 | -1.944E+01 |
| 8 | -1.3295 | 1.2072E+00 | -6.1979E+00 | 1.9775E+01 | -4.3572E+01 | 6.5877E+01 | -6.6692E+01 | 4.3223E+01 |
| 9 | -0.49778 | 5.8198E-02 | -1.6983E+00 | 3.822E+00 | -5.1923E+00 | 4.292E+00 | -2.0329E+00 | 4.7312E-01 |
| 10 | -4.7855 | 9.5056E-02 | -8.0527E-01 | 1.3824E+00 | -1.4285E+00 | 9.4132E-01 | -3.8983E-01 | 9.7391E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | -1.1448E+07 | 4.0201E+06 |
| 4 | -9.1698E+05 | 6.7664E+05 |
| 5 | 2.4145E+03 | -7.4283E+02 |
| 6 | 4.3499E+01 | -1.0331E+01 |
| 7 | 9.8931E+00 | -2.3299E+00 |
| 8 | -1.6095E+01 | 2.5915E+00 |
| 9 | -2.2747E-02 | -6.4482E-03 |
| 10 | -1.3332E-02 | 7.6327E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.515 | mm | 0.00606 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -0.625 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

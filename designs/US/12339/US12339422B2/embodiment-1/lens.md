# Miniature camera lens, 6 elements, 2.233 mm, f/2.3

- lens: US12339422B2/embodiment-1
- source: US12339422B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.233
- f_number: 2.3
- half_field_deg: 57.845
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.233 mm at f/2.3, with a half field of
57.845 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.129 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.748 | 0.5 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 2.952 | 0.448 | air | asphere |
| 3 | 2.696 | 0.263 | 1.615 / 25.92 | element 2, asphere |
| 4 | 3.847 | 0.208 | air | asphere |
| 5 | -5000 | 0.583 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -1.617 | 0.288 | air | asphere |
| 7 | 4.333 | 0.24 | 1.67 / 19.39 | element 4, asphere |
| 8 | 2.562 | 0.175 | air | asphere |
| 9 | -4.267 | 1.234 | 1.5439 / 55.95 | element 5, asphere |
| 10 | -0.819 | 0.04 | air | asphere |
| 11 | 2.63 | 0.622 | 1.6448 / 22.44 | element 6, asphere |
| 12 | 0.823 | 0.497 | air | asphere |
| 13 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 14 | infinity | 0.583 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4665E-01 | -8.411E-02 | 4.7231E-02 | -1.6566E-02 | 3.258E-03 | -2.3364E-04 | 0 |
| 2 | 0 | 2.3182E-01 | -3.1398E-02 | -3.9357E-01 | 1.0592E+00 | -1.3606E+00 | 8.6713E-01 | -2.6361E-01 |
| 3 | 0 | -3.1783E-02 | -2.3344E-01 | 4.0524E-01 | -1.3705E+00 | 2.8334E+00 | -2.4314E+00 | 7.4634E-01 |
| 4 | 0 | -1.2338E-02 | 1.9556E-01 | -2.2732E+00 | 1.0321E+01 | -2.0101E+01 | 1.7414E+01 | 0 |
| 5 | 0 | -4.1217E-02 | -7.5516E-01 | 6.4606E+00 | -3.7728E+01 | 1.235E+02 | -2.1429E+02 | 1.5149E+02 |
| 6 | 0 | -2.7234E-01 | 1.7026E-01 | -4.9972E-01 | 9.6109E-01 | -2.5331E+00 | 3.7326E+00 | -2.6293E+00 |
| 7 | 0 | -5.5346E-01 | 5.9706E-01 | -1.6248E+00 | 3.9839E+00 | -5.6367E+00 | 4.6147E+00 | -2.1147E+00 |
| 8 | 0 | -3.3865E-01 | 2.2297E-01 | -1.2094E-01 | 1.0962E-01 | -2.7144E-02 | -6.8871E-02 | 6.8558E-02 |
| 9 | 0 | 8.9425E-02 | -1.5171E-01 | 2.5761E-01 | -3.9773E-01 | 4.3297E-01 | -2.8479E-01 | 1.0891E-01 |
| 10 | -1 | 3.3552E-01 | -6.2015E-01 | 9.7775E-01 | -1.1487E+00 | 9.4042E-01 | -5.0933E-01 | 1.7178E-01 |
| 11 | 0 | -1.4472E-01 | 3.724E-02 | -4.7131E-04 | -6.5603E-03 | 3.4063E-03 | -8.4424E-04 | 1.141E-04 |
| 12 | -4.7338 | -6.8199E-02 | 2.8088E-02 | -9.0051E-03 | 1.9343E-03 | -2.6295E-04 | 1.9922E-05 | -4.6664E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 2.9994E-02 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 4.2685E-01 | 0 |
| 8 | -2.5295E-02 | 3.4561E-03 |
| 9 | -2.2511E-02 | 1.9565E-03 |
| 10 | -3.2272E-02 | 2.5608E-03 |
| 11 | -8.0738E-06 | 2.3198E-07 |
| 12 | -3.3148E-08 | 1.7372E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.233 | mm | 0.00893 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_16 of surface 5 is printed 1.5149E-02, between -2.1429E+02 for A_14 and zero. It is read as
  1.5149E+02: the spot shrinks from 181 µm to 1 µm on the axis and from 349 µm to 2 µm in the field.
- The patent prints d0 = -1.34 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

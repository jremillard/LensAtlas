# Infrared camera lens for distance measurement, 2 elements, f/1.4

- lens: US12174344B2/embodiment-3
- source: US12174344B2
- example: Embodiment 3, in text.md
- type: infrared camera lens for distance measurement
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.94
- reading: AI

## Description

An infrared camera lens for distance measurement by Sekonix Co., Ltd. from the patent "Small lens
system for TOF". It has 2 elements and six aspheric surfaces. It is the camera lens of a
time-of-flight system, which measures distances with infrared light of 940 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent prints no wavelength for the indices. They are the ones at 940 nm, the working
  wavelength: BK7 has 1.508 there, not at the d line. The Abbe numbers are those at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.4 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.999 | 1.04 | 1.641 / 19.5 | element 1, stop, asphere |
| 2 | 3.1 | 0.17 | air | asphere |
| 3 | infinity | 0.53 | 1.641 / 19.5 | corrector, element 2, asphere |
| 4 | infinity | 0.19 | air | asphere |
| 5 | 0.817 | 0.42 | 1.525 / 56 | element 3, asphere |
| 6 | 1.167 | 0.31 | air | asphere |
| 7 | infinity | 0.21 | 1.508 / 64.2 | plate |
| 8 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.30796 | -1.3013E-01 | 1.08606E+00 | -6.68814E+00 | 2.32489E+01 | -4.94278E+01 | 6.50128E+01 | -5.16165E+01 | 2.26457E+01 | -4.21274E+00 |
| 2 | 6.07089 | -2.3147E-01 | 1.0978E+00 | -6.66841E+00 | 2.29181E+01 | -5.15695E+01 | 7.30107E+01 | -6.1331E+01 | 2.78008E+01 | -5.23888E+00 |
| 3 | 99 | -2.8474E-01 | 1.81231E+00 | -9.39364E+00 | 3.22179E+01 | -7.3322E+01 | 1.06169E+02 | -9.18468E+01 | 4.30264E+01 | -8.38971E+00 |
| 4 | 99 | -8.3099E-01 | 2.23704E+00 | -3.4086E+00 | -4.3859E-01 | 1.618E+01 | -3.80984E+01 | 4.49732E+01 | -2.77739E+01 | 7.12804E+00 |
| 5 | -4.46724 | -7.364E-02 | -3.0911E-01 | 5.1838E-01 | -5.653E-02 | -8.8786E-01 | 1.29155E+00 | -8.4163E-01 | 2.6973E-01 | -3.436E-02 |
| 6 | -6.67719 | 4.1176E-01 | -1.58426E+00 | 2.99054E+00 | -3.64585E+00 | 2.94862E+00 | -1.57288E+00 | 5.3256E-01 | -1.0391E-01 | 8.91E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_element1 | refractive power of element 1 in air |  | 0.16 | 1/mm | 0.006 | printed | the text below table 6 of text.md |
| power_element2 | refractive power of element 2 in air |  | 0 | 1/mm | 0.0006 | printed | the text below table 6 of text.md |
| power_element3 | refractive power of element 3 in air |  | 0.27 | 1/mm | 0.006 | printed | the text below table 6 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no field. The table gives a focal length of 2.753 mm. The
  printed refractive powers of the single lenses follow from the table.
- The last thickness is the sum of the two printed ones, 1.00 and 0.03 mm.
- At 940 nm: rays on the axis that fill 75 % of the aperture meet within 20 micrometers (rms) at the
  printed image plane, and at 20 degrees rays that fill half of it within 18. Rays near the edge of
  the full aperture at large angles do not meet, a real lens has to block them.
- The table was read by an AI from the text of the patent and traced before it was taken.

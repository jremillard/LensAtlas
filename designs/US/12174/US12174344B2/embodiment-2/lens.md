# Infrared camera lens for distance measurement, 3 elements, f/1.4

- lens: US12174344B2/embodiment-2
- source: US12174344B2
- example: Embodiment 2, in text.md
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
system for TOF". It has 3 elements and six aspheric surfaces. It is the camera lens of a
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
| 1 | 2.002 | 1.03 | 1.641 / 19.5 | element 1, stop, asphere |
| 2 | 3.681 | 0.16 | air | asphere |
| 3 | -13.205 | 0.59 | 1.641 / 19.5 | element 2, asphere |
| 4 | -13.707 | 0.18 | air | asphere |
| 5 | 0.808 | 0.39 | 1.525 / 56 | element 3, asphere |
| 6 | 1.064 | 0.31 | air | asphere |
| 7 | infinity | 0.21 | 1.508 / 64.2 | plate |
| 8 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.35484 | -1.2793E-01 | 1.08072E+00 | -6.68141E+00 | 2.32468E+01 | -4.94317E+01 | 6.50143E+01 | -5.16165E+01 | 2.26457E+01 | -4.21274E+00 |
| 2 | 8.60248 | -2.2074E-01 | 1.09242E+00 | -6.6755E+00 | 2.29232E+01 | -5.15642E+01 | 7.30113E+01 | -6.1331E+01 | 2.78008E+01 | -5.23888E+00 |
| 3 | 99 | -2.5959E-01 | 1.79832E+00 | -9.40701E+00 | 3.22129E+01 | -7.33074E+01 | 1.06166E+02 | -9.18468E+01 | 4.30264E+01 | -8.38971E+00 |
| 4 | 99 | -7.7587E-01 | 2.16169E+00 | -3.29861E+00 | -5.2368E-01 | 1.61801E+01 | -3.80984E+01 | 4.49732E+01 | -2.77738E+01 | 7.12804E+00 |
| 5 | -4.23836 | -1.2069E-01 | -2.6629E-01 | 5.1129E-01 | -6.456E-02 | -8.8988E-01 | 1.29295E+00 | -8.4047E-01 | 2.6911E-01 | -3.437E-02 |
| 6 | -5.51974 | 3.5351E-01 | -1.53039E+00 | 2.97339E+00 | -3.64913E+00 | 2.95037E+00 | -1.57261E+00 | 5.3251E-01 | -1.0392E-01 | 8.89E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_element1 | refractive power of element 1 in air |  | 0.18 | 1/mm | 0.006 | printed | the text below table 4 of text.md |
| power_element2 | refractive power of element 2 in air |  | -0.0009 | 1/mm | 0.0006 | printed | the text below table 4 of text.md |
| power_element3 | refractive power of element 3 in air |  | 0.24 | 1/mm | 0.006 | printed | the text below table 4 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no field. The table gives a focal length of 2.753 mm. The
  printed refractive powers of the single lenses follow from the table.
- The last thickness is the sum of the two printed ones, 1.00 and 0.03 mm.
- At 940 nm: rays on the axis that fill 75 % of the aperture meet within 14 micrometers (rms) at the
  printed image plane, and at 20 degrees rays that fill half of it within 17. Rays near the edge of
  the full aperture at large angles do not meet, a real lens has to block them.
- The table was read by an AI from the text of the patent and traced before it was taken.

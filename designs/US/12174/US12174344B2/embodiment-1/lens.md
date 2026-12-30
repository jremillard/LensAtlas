# Infrared camera lens for distance measurement, 3 elements, f/1.4

- lens: US12174344B2/embodiment-1
- source: US12174344B2
- example: Embodiment 1, in text.md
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
| 1 | 2.198 | 1.3 | 1.641 / 19.5 | element 1, stop, asphere |
| 2 | 3.498 | 0.17 | air | asphere |
| 3 | -100 | 0.35 | 1.641 / 19.5 | element 2, asphere |
| 4 | -105.18 | 0.18 | air | asphere |
| 5 | 0.924 | 0.57 | 1.525 / 56 | element 3, asphere |
| 6 | 1.437 | 0.31 | air | asphere |
| 7 | infinity | 0.21 | 1.508 / 64.2 | plate |
| 8 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.06056 | -1.2751E-01 | 1.07769E+00 | -6.74626E+00 | 2.4107E+01 | -5.28234E+01 | 7.17153E+01 | -5.87876E+01 | 2.66258E+01 | -5.1118E+00 |
| 2 | 5.50466 | -1.169E-01 | 4.1234E-01 | -1.27312E+00 | -1.68791E+00 | 1.57671E+01 | -3.88429E+01 | 4.80989E+01 | -2.98598E+01 | 7.34881E+00 |
| 3 | 99 | -3.4432E-01 | 2.30971E+00 | -1.05132E+01 | 3.15775E+01 | -6.40948E+01 | 8.25213E+01 | -6.20629E+01 | 2.44169E+01 | -3.80855E+00 |
| 4 | 99 | -9.3687E-01 | 2.78525E+00 | -5.15005E+00 | 1.88804E+00 | 1.73678E+01 | -4.80981E+01 | 6.13319E+01 | -3.9794E+01 | 1.05634E+01 |
| 5 | -3.67314 | -5.1218E-01 | 1.41258E+00 | -3.66993E+00 | 6.75817E+00 | -8.44811E+00 | 6.8685E+00 | -3.41072E+00 | 9.1923E-01 | -9.996E-02 |
| 6 | -26.3469 | 6.9793E-01 | -2.23055E+00 | 4.04211E+00 | -4.83187E+00 | 3.84011E+00 | -2.00285E+00 | 6.5746E-01 | -1.2311E-01 | 1.002E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_element1 | refractive power of element 1 in air |  | 0.15 | 1/mm | 0.006 | printed | the text below table 2 of text.md |
| power_element2 | refractive power of element 2 in air |  | -0.0003 | 1/mm | 0.0006 | printed | the text below table 2 of text.md |
| power_element3 | refractive power of element 3 in air |  | 0.28 | 1/mm | 0.006 | printed | the text below table 2 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints -64.09480 for A6 and 31.57750 for A7 of surface 3. The two are swapped here: as
  printed the lens forms no image at all (blur 3 mm on the axis), swapped the axis is sharp to 2
  micrometers, and the signs then alternate as in the other embodiments.
- The patent prints no focal length and no field. The table gives a focal length of 2.755 mm. The
  printed refractive powers of the single lenses follow from the table.
- The last thickness is the sum of the two printed ones, 0.88 and 0.03 mm.
- At 940 nm: rays on the axis that fill 75 % of the aperture meet within 2 micrometers (rms) at the
  printed image plane, and at 20 degrees rays that fill half of it within 16. Rays near the edge of
  the full aperture at large angles do not meet, a real lens has to block them.
- The table was read by an AI from the text of the patent and traced before it was taken.

# F-theta lens for aerial cameras, 37 mm F/2.8, 88.7 degrees

- lens: US10859798B2/table-2
- source: US10859798B2
- example: Table 2, embodiment of Fig. 6, in text.md
- type: aerial camera, f-theta
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.93
- f_number: 2.8
- half_field_deg: 44.36
- wavelength_um: 0.55
- reading: AI

## Description

A camera lens for watching wide areas from an airplane, by BAE Systems, from the patent "Wide field
of view F-theta lens". Its 14 elements let the picture height grow evenly with the field angle to
0.035 %, and the light meets the sensor of 57 mm diameter at right angles.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm; the Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -156.26291 | 5 | 1.48899 / 70.25 | glass S-FSL5, asphere |
| 2 | 31.29737 | 25.710059 | air |  |
| 3 | -43.81249 | 15 | 1.62261 / 60.29 | glass S-BSM16, asphere |
| 4 | -57.15761 | 2 | air |  |
| 5 | 331.35575 | 10 | 1.76098 / 27.58 | glass SF4 |
| 6 | -241.8791 | 2 | air |  |
| 7 | 70.01799 | 7.779247 | 1.62261 / 60.32 | glass N-SK16 |
| 8 | -566.86342 | 13.633405 | air |  |
| 9 | -140.55343 | 5 | 1.48899 / 70.25 | glass S-FSL5 |
| 10 | -57.90215 | 2 | air | asphere |
| 11 | -117.48866 | 5 | 1.58701 / 40.83 | glass LF5G15 |
| 12 | 239.25983 | 4.326788 | air | asphere |
| 13 | infinity | 4.150582 | air | aperture stop |
| 14 | -445.03509 | 5 | 1.65762 / 39.70 | glass N-KZFS5 |
| 15 | 32.13367 | 5.631605 | 1.65362 / 55.89 | glass N-LAK22 |
| 16 | -4255.68909 | 2 | air |  |
| 17 | 40.35081 | 12.727917 | 1.49830 / 81.54 | glass S-FPL51 |
| 18 | -35.02718 | 2 | air |  |
| 19 | -55.7513 | 5 | 1.65762 / 39.70 | glass N-KZFS5, asphere |
| 20 | 53.75525 | 4.375314 | air |  |
| 21 | 76.13685 | 14.750083 | 1.49830 / 81.54 | glass S-FPL51 |
| 22 | -36.93684 | 2 | air |  |
| 23 | -60.91077 | 5 | 1.62366 / 36.43 | glass N-F2 |
| 24 | 84.56671 | 4.047927 | air |  |
| 25 | 95.61004 | 14.649946 | 1.85415 / 23.78 | glass S-TIH53, asphere |
| 26 | -66.94093 | 6.222224 | air |  |
| 27 | -46.61453 | 5 | 1.83876 / 37.16 | glass S-LAH60 |
| 28 | -1571.31954 | 9.994903 | air |  |

The patent names glasses only. The indices are those of the glass catalogs of Schott and Ohara at
550 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.91925E-06 | -8.30184E-10 | 3.38411E-13 | -1.04447E-16 | 1.57829E-20 |
| 3 | 0 | -2.70174E-07 | 4.88008E-10 | -7.29139E-14 | 2.636E-17 | 7.83185E-20 |
| 10 | 0 | 1.01388E-06 | 1.34702E-09 | -9.50185E-12 | 1.87555E-14 | -1.44974E-17 |
| 12 | 0 | 8.15966E-07 | -3.15451E-09 | 5.80318E-11 | -2.49301E-13 | 5.19774E-16 |
| 19 | 0 | -1.09742E-05 | -3.47223E-09 | -2.89703E-12 | 1.90193E-15 | 0 |
| 25 | 0 | 1.96818E-06 | -6.71647E-10 | 1.77385E-13 | 5.71892E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, printed as the calibrated focal length of the scan law |  | 36.9291 | mm | 0.02 | printed | text above table 1 |
| bf | paraxial focus from the last surface of the table |  | 9.994903 | mm | 0.01 | printed | table 2 |
| h_0.05 | real image height of the chief ray | field angle 2.218 degrees | 1.430066 | mm | 0.002 | printed | table 1 |
| h_0.50 | real image height of the chief ray | field angle 22.18 degrees | 14.295527 | mm | 0.004 | printed | table 1 |
| h_1.00 | real image height of the chief ray | field angle 44.36 degrees | 28.595022 | mm | 0.02 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 1 is printed 156.26291 and taken as -156.26291. The text
  calls the first element a double concave lens, and only so does the lens have the printed focal
  length and image distance.
- The glass "KZFSN5" of the table is taken as the present glass N-KZFS5 and "SKI6" as N-SK16. With
  the older glasses KzFSN5 and SK16, which have slightly other indices, the picture is blurred over
  0.03 mm; with these it is sharp everywhere.
- Traced in space with 95 % of the aperture, points on the axis and at 25, 50, 75 and 95 % of the
  half field are blurred over 0.8, 0.9, 1.2, 1.0, 1.5 micrometers rms at 550 nm. The mean image
  heights at half and full field are 14.295 and 28.595 mm; printed are 14.296 and 28.595 mm for the
  chief ray.
- The text puts the glass of element 204 into the row of surface 16; here it stands at surface 15,
  in front of which the cemented face lies.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection lens with an image inside, 19 elements, 5.4783 mm, f/2.11

- lens: US10151906B2/example-3
- source: US10151906B2
- example: Example 3, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.4783
- f_number: 2.11
- half_field_deg: 64.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection-type display apparatus, and imaging apparatus". It has 19 elements with 6 aspheric
surfaces. The focal length is 5.4783 mm at f/2.11, with a half field of 64.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 710 from surface 1.
- Stop: not given in the text. Use surface 24. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.0037 | 3.5994 | 1.53158 / 55.08 | asphere |
| 2 | -9.6692 | 7.5001 | air | asphere |
| 3 | 96.4086 | 3.5912 | 1.713 / 53.87 |  |
| 4 | 20.3642 | 4.6558 | air |  |
| 5 | 31.6359 | 1.7991 | 1.6968 / 55.53 | asphere |
| 6 | 13.7757 | 10.5318 | air |  |
| 7 | -50.7988 | 4.0621 | 1.804 / 46.58 |  |
| 8 | -42.6551 | 2.4997 | air |  |
| 9 | -4571.9307 | 2.2885 | 1.804 / 46.58 |  |
| 10 | -113.2272 | 19.9995 | air |  |
| 11 | 62.9092 | 5.7134 | 1.497 / 81.54 |  |
| 12 | -29.0903 | 0.2006 | air |  |
| 13 | 30.4326 | 8.9026 | 1.603 / 65.44 |  |
| 14 | -28.169 | 1.3501 | 1.80518 / 25.46 |  |
| 15 | 28.169 | 8.0771 | 1.6968 / 55.53 |  |
| 16 | -73.9394 | 11.968 | air |  |
| 17 | -22.2911 | 4.0007 | 1.491 / 57.58 | asphere |
| 18 | -19.1034 | 21.1265 | air | asphere |
| 19 | 161.1602 | 11.0338 | 1.68893 / 31.07 | asphere |
| 20 | -31.6689 | 22.6293 | air |  |
| 21 | -108.9439 | 2.0099 | 1.497 / 81.54 |  |
| 22 | 99.737 | 7.2116 | 1.90366 / 31.31 |  |
| 23 | -59.4708 | 33.8463 | air |  |
| 24 | -19.9553 | 2.8799 | 1.6727 / 32.10 |  |
| 25 | 47.7516 | 1.1154 | air |  |
| 26 | -651.3758 | 5.0311 | 1.59282 / 68.62 |  |
| 27 | -17.48 | 1.099 | air |  |
| 28 | -14.8449 | 0.9992 | 1.80809 / 22.76 |  |
| 29 | -233.6406 | 6.0626 | 1.603 / 65.44 |  |
| 30 | -23.2241 | 0.2007 | air |  |
| 31 | -575.5237 | 8.7163 | 1.59282 / 68.62 |  |
| 32 | -27.4916 | 0.1996 | air |  |
| 33 | 63.6867 | 5.4945 | 1.89286 / 20.36 |  |
| 34 | -260.5548 | 18.5051 | air |  |
| 35 | infinity | 50 | 1.51633 / 64.14 | plane plate |
| 36 | infinity | 0.0008587711 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.609015543 | 2.696947412E-03 | -4.708905968E-05 | -1.121916246E-05 | 9.261167429E-07 | -3.053132089E-08 | 2.774197006E-10 | 1.202808123E-11 | -3.993106297E-13 | 2.992348863E-15 | 3.822237135E-17 | -3.218919233E-21 | -2.555650564E-20 | 3.999924862E-22 | -1.925533874E-24 |
| 2 | -4.853348402 | 2.048917128E-03 | -4.091996327E-05 | 2.174912735E-05 | -3.234642508E-06 | 1.448351584E-07 | 1.87033544E-09 | -3.525814219E-10 | 7.840963647E-12 | 1.170144381E-13 | -1.042716044E-15 | -4.591087076E-16 | 1.973231953E-17 | -3.370422568E-19 | 2.190856417E-21 |
| 5 | 0 | 0 | -4.15836501E-05 | 0 | 6.346415846E-08 | 0 | 1.347146047E-12 | 0 | -2.568431275E-14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | -3.458468092 | -1.403382622E-04 | -3.267332951E-08 | 2.468665204E-08 | -1.130537324E-08 | 3.75703953E-09 | -9.938343828E-10 | 2.082071139E-10 | -3.249612807E-11 | 3.519316408E-12 | -2.417779291E-13 | 8.518755227E-15 | 1.133185026E-17 | -1.15474819E-17 | 2.784988246E-19 |
| 18 | -32.02770705 | -5.139901573E-04 | -2.785929736E-04 | 3.242704939E-06 | 1.540077409E-05 | -1.967755169E-06 | 7.585592366E-09 | 9.461359014E-09 | 1.577327081E-10 | -2.571173341E-11 | -6.745501105E-12 | 2.427729707E-13 | 6.345724997E-14 | -5.214576701E-15 | 1.156484306E-16 |
| 19 | 0 | 0 | -4.702958906E-06 | 0 | 8.925770924E-10 | 0 | -1.791411748E-12 | 0 | -2.751619281E-16 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4783 | mm | 0.0219 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. With the stop at this surface the traced
  picture is sharp up to the edge of the field.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.

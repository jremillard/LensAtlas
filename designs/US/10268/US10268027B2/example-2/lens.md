# Projection lens with an image inside, 23 elements, 3.12 mm, f/2.39

- lens: US10268027B2/example-2
- source: US10268027B2
- example: Example 2, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.39
- half_field_deg: 77.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system, imaging
apparatus, and projection-type display apparatus". It has 23 elements with 6 aspheric surfaces. The
focal length is 3.12 mm at f/2.39, with a half field of 77.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 83.8 behind surface 30, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.6 | 3.599 | 1.53158 / 55.08 | asphere |
| 2 | -1345.8873 | 8.299 | air | asphere |
| 3 | 85.8974 | 1.4991 | 1.7725 / 49.60 |  |
| 4 | 29.5414 | 10.2511 | air |  |
| 5 | 38.267 | 1.4991 | 2.00178 / 19.32 |  |
| 6 | 32.2629 | 11.4138 | air |  |
| 7 | 151.424 | 1.5007 | 1.95906 / 17.47 |  |
| 8 | 40.1025 | 5.999 | air |  |
| 9 | 182.2222 | 1.3992 | 1.618 / 63.33 |  |
| 10 | 47.8657 | 15.8968 | air |  |
| 11 | -36.6563 | 1.8254 | 1.48749 / 70.24 | asphere |
| 12 | -655.5534 | 7.5015 | air |  |
| 13 | -315.5639 | 5.685 | 1.92119 / 23.96 |  |
| 14 | -47.7334 | 9.9991 | air |  |
| 15 | 62.3934 | 10.0202 | 1.762 / 40.10 |  |
| 16 | -227.349 | 4.1988 | 1.83481 / 42.72 |  |
| 17 | 212.0398 | 48.6271 | air |  |
| 18 | 93.4591 | 5.9991 | 1.59522 / 67.73 |  |
| 19 | -60.2895 | 1.3539 | air |  |
| 20 | 54.4379 | 14.1366 | 1.755 / 52.32 |  |
| 21 | -31.8382 | 2.6995 | 1.92286 / 20.88 |  |
| 22 | 37.5307 | 11.7846 | air |  |
| 23 | -68.4799 | 8.5522 | 1.83481 / 42.72 | asphere |
| 24 | -31.0918 | 25.0341 | air | asphere |
| 25 | 257.4196 | 22.4608 | 1.53775 / 74.70 | asphere |
| 26 | 86.8813 | 13.307 | 2.00178 / 19.32 |  |
| 27 | -536.1862 | 134.2059 | air |  |
| 28 | 970.0241 | 3.1982 | 2.00178 / 19.32 |  |
| 29 | 63.2172 | 21.3584 | 1.85478 / 24.80 |  |
| 30 | -103.2309 | 85.0367 | air |  |
| 31 | 30.6601 | 3.1665 | 1.497 / 81.54 |  |
| 32 | -94.2073 | 0.4497 | air |  |
| 33 | 25.2366 | 1.5254 | 1.53775 / 74.70 |  |
| 34 | 17.771 | 10.556 | air |  |
| 35 | -22.6271 | 9.1734 | 1.85478 / 24.80 |  |
| 36 | 32.3752 | 5.5102 | 1.741 / 52.64 |  |
| 37 | -33.775 | 8.0432 | air |  |
| 38 | 317.9268 | 2.4996 | 1.94595 / 17.98 |  |
| 39 | -95.2879 | 7.0877 | air |  |
| 40 | -92.3017 | 14.0231 | 2.00178 / 19.32 |  |
| 41 | -48.4172 | 13.1 | air |  |
| 42 | infinity | 32.3 | 1.51633 / 64.14 | plane plate |
| 43 | infinity | 0.5228623 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.3591752 | 5.6603425E-04 | 1.4975709E-05 | -1.3856927E-06 | 1.8159594E-08 | 7.2958194E-10 | -1.8866025E-11 | -2.3759668E-13 | 1.0021352E-14 | 4.1320237E-17 | -3.1959863E-18 | -7.626156E-21 | 7.4596275E-22 | 1.9709806E-24 | -1.3411695E-25 | -2.320915E-28 | 1.4834036E-29 | 2.7974048E-33 | -6.4095388E-34 |
| 2 | -159.77601 | 8.6892834E-04 | -1.3828619E-04 | 2.8704384E-05 | -3.9237127E-06 | 3.6668453E-07 | -2.446811E-08 | 1.1877691E-09 | -4.2243804E-11 | 1.1000307E-12 | -2.077319E-14 | 2.7772279E-16 | -2.4916923E-18 | 1.3191404E-20 | -2.7294471E-23 | 7.1718012E-27 | -7.8462265E-28 | -4.2551979E-31 | 5.4641661E-32 |
| 11 | 0.5367966 | -1.7641035E-05 | 5.7162558E-07 | 5.3922381E-09 | 1.0872571E-10 | 4.647498E-12 | -1.8805496E-13 | -2.7220191E-15 | 6.3212296E-17 | 5.9274506E-19 | -1.0775983E-20 | -6.7275117E-23 | 1.0642825E-24 | 4.2274599E-27 | -6.1399461E-29 | -1.395606E-31 | 1.9181484E-33 | 1.8920395E-36 | -2.5055403E-38 |
| 23 | -1.27596123 | -1.3366986E-04 | 6.5601698E-05 | -5.0548503E-06 | -2.1466984E-07 | 6.2620165E-08 | -1.7993811E-09 | -3.309045E-10 | 2.0957271E-11 | 7.5342315E-13 | -8.8615783E-14 | -7.7543057E-18 | 1.8537081E-16 | -3.2765477E-18 | -1.8149361E-19 | 5.7856799E-21 | 4.4838089E-23 | -3.2288826E-24 | 2.8460304E-26 |
| 24 | -0.35140576 | -1.5884896E-04 | 7.1608118E-05 | -3.5638044E-06 | -2.224977E-07 | 3.7318347E-08 | 6.6531192E-11 | -2.1922562E-10 | 5.1711944E-12 | 7.1159904E-13 | -2.8647683E-14 | -1.2065288E-15 | 6.9429403E-17 | 8.9656942E-19 | -8.4206778E-20 | -2.0537544E-23 | 4.7348794E-23 | -2.171749E-25 | -8.4338153E-27 |
| 25 | -1.555884 | 2.6483925E-04 | 8.9027328E-06 | -5.0017908E-07 | -2.9527714E-08 | 6.7148171E-10 | 4.8019361E-11 | -8.6230795E-13 | -4.175636E-14 | 7.3353204E-16 | 2.1617838E-17 | -3.6479887E-19 | -7.1038618E-21 | 1.0250609E-22 | 1.4984869E-24 | -1.5115242E-26 | -1.8863213E-28 | 9.1094159E-31 | 1.0790073E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent has no surface with the number 34 or 35 in this table. The surfaces are counted on
  without a gap here.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.

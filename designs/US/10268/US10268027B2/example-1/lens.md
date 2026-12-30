# Projection lens with an image inside, 22 elements, 3.08 mm, f/2.39

- lens: US10268027B2/example-1
- source: US10268027B2
- example: Example 1, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.39
- half_field_deg: 77.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system, imaging
apparatus, and projection-type display apparatus". It has 22 elements with 6 aspheric surfaces. The
focal length is 3.08 mm at f/2.39, with a half field of 77.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 89.3 behind surface 29, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.3443 | 3.5991 | 1.53158 / 55.08 | asphere |
| 2 | 46127.4802 | 8.3008 | air | asphere |
| 3 | 82.1746 | 1.5005 | 1.72916 / 54.68 |  |
| 4 | 27.7191 | 13.183 | air |  |
| 5 | 38.5851 | 1.4991 | 2.00178 / 19.32 |  |
| 6 | 33.4913 | 8.7152 | air |  |
| 7 | 106.8343 | 1.5001 | 1.94595 / 17.98 |  |
| 8 | 39.3345 | 5.2297 | air |  |
| 9 | 136.0958 | 1.399 | 1.72916 / 54.68 |  |
| 10 | 44.7072 | 16.4313 | air |  |
| 11 | -35.2169 | 2.3745 | 1.53775 / 74.70 | asphere |
| 12 | -6014.4444 | 7.7409 | air |  |
| 13 | -277.9526 | 6.6256 | 1.91082 / 35.25 |  |
| 14 | -47.6514 | 13.5086 | air |  |
| 15 | 65.2623 | 6.3195 | 2.001 / 29.13 |  |
| 16 | 185.7249 | 51.9928 | air |  |
| 17 | 99.2876 | 6.2555 | 1.59522 / 67.73 |  |
| 18 | -61.8718 | 0.5178 | air |  |
| 19 | 57.0809 | 13.3054 | 1.755 / 52.32 |  |
| 20 | -31.1126 | 2.7 | 1.92286 / 20.88 |  |
| 21 | 39.4356 | 11.0176 | air |  |
| 22 | -69.2414 | 8.4176 | 1.83481 / 42.72 | asphere |
| 23 | -31.7058 | 24.2336 | air | asphere |
| 24 | 179.1681 | 25.0195 | 1.53775 / 74.70 | asphere |
| 25 | 97.3983 | 11.0005 | 2.00178 / 19.32 |  |
| 26 | -461.9373 | 138.8549 | air |  |
| 27 | 882.3511 | 3.1993 | 2.00178 / 19.32 |  |
| 28 | 65.985 | 20.1523 | 1.85478 / 24.80 |  |
| 29 | -106.4267 | 92.4994 | air |  |
| 30 | 30.2294 | 3.1003 | 1.497 / 81.54 |  |
| 31 | -109.7667 | 0.2008 | air |  |
| 32 | 25.1714 | 1.4991 | 1.53775 / 74.70 |  |
| 33 | 18.0121 | 11.9637 | air |  |
| 34 | -23.0584 | 7.0278 | 1.85478 / 24.80 |  |
| 35 | 31.0768 | 4.5113 | 1.741 / 52.64 |  |
| 36 | -33.9632 | 12.2094 | air |  |
| 37 | 744.9768 | 2.499 | 1.94595 / 17.98 |  |
| 38 | -82.614 | 6.5425 | air |  |
| 39 | -90.5831 | 6.0004 | 2.00178 / 19.32 |  |
| 40 | -46.7006 | 13.1 | air |  |
| 41 | infinity | 32.3 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | 0.5204246 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.3591752 | 5.6603425E-04 | 1.4975709E-05 | -1.3856927E-06 | 1.8159594E-08 | 7.2958194E-10 | -1.8866025E-11 | -2.3759668E-13 | 1.0021352E-14 | 4.1320237E-17 | -3.1959863E-18 | -7.626156E-21 | 7.4596275E-22 | 1.9709806E-24 | -1.3411695E-25 | -2.320915E-28 | 1.4834036E-29 | 2.7974048E-33 | -6.4095388E-34 |
| 2 | -159.77601 | 8.6892834E-04 | -1.3828619E-04 | 2.8704384E-05 | -3.9237127E-06 | 3.6668453E-07 | -2.446811E-08 | 1.1877691E-09 | -4.2243804E-11 | 1.1000307E-12 | -2.077319E-14 | 2.7772279E-16 | -2.4916923E-18 | 1.3191404E-20 | -2.7294471E-23 | 7.1718012E-27 | -7.8462265E-28 | -4.2551979E-31 | 5.4641661E-32 |
| 11 | 0.3797987 | -3.1014819E-05 | 1.3801705E-06 | 2.576753E-09 | -7.5285264E-10 | 7.2410286E-12 | 2.288594E-13 | -3.0727043E-15 | -4.1450072E-17 | 5.6042404E-19 | 4.5641979E-21 | -5.5254441E-23 | -3.0436375E-25 | 3.0661267E-27 | 1.1870554E-29 | -9.0240402E-32 | -2.4545682E-34 | 1.0976001E-36 | 2.0280825E-39 |
| 22 | -1.27596123 | -1.3366986E-04 | 6.5601698E-05 | -5.0548503E-06 | -2.1466984E-07 | 6.2620165E-08 | -1.7993811E-09 | -3.309045E-10 | 2.0957271E-11 | 7.5342315E-13 | -8.8615783E-14 | -7.7543057E-18 | 1.8537081E-16 | -3.2765477E-18 | -1.8149361E-19 | 5.7856799E-21 | 4.4838089E-23 | -3.2288826E-24 | 2.8460304E-26 |
| 23 | -0.35140576 | -1.5884896E-04 | 7.1608118E-05 | -3.5638044E-06 | -2.224977E-07 | 3.7318347E-08 | 6.6531192E-11 | -2.1922562E-10 | 5.1711944E-12 | 7.1159904E-13 | -2.8647683E-14 | -1.2065288E-15 | 6.9429403E-17 | 8.9656942E-19 | -8.4206778E-20 | -2.0537544E-23 | 4.7348794E-23 | -2.171749E-25 | -8.4338153E-27 |
| 24 | -2.8796674 | 2.5928953E-04 | 5.2665269E-06 | -4.5796081E-07 | -1.8810467E-08 | 5.0696963E-10 | 3.0532762E-11 | -4.6710466E-13 | -2.7065836E-14 | 3.0529349E-16 | 1.4891425E-17 | -1.2590616E-19 | -5.3498782E-21 | 3.052255E-23 | 1.2265113E-24 | -3.9415166E-27 | -1.6159773E-28 | 2.0830248E-31 | 9.2091074E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | Table 1 |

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

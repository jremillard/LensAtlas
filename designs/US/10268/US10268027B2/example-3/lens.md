# Projection lens with an image inside, 21 elements, 3.32 mm, f/2.38

- lens: US10268027B2/example-3
- source: US10268027B2
- example: Example 3, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 2.38
- half_field_deg: 77.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system, imaging
apparatus, and projection-type display apparatus". It has 21 elements with 7 aspheric surfaces. The
focal length is 3.32 mm at f/2.38, with a half field of 77.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.68 behind surface 29, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.157 | 3.7758 | 1.53158 / 55.08 | asphere |
| 2 | -168.8428 | 8.9001 | air | asphere |
| 3 | 101.2512 | 1.4996 | 1.91082 / 35.25 |  |
| 4 | 32.9595 | 12.6041 | air |  |
| 5 | 51.2677 | 1.5003 | 1.95375 / 32.32 |  |
| 6 | 37.8029 | 12.5307 | air |  |
| 7 | -1277.1908 | 1.4991 | 2.00178 / 19.32 | asphere |
| 8 | 62.081 | 17.999 | air |  |
| 9 | -38.313 | 2.4557 | 1.55032 / 75.50 | asphere |
| 10 | -460.9335 | 6.9993 | air |  |
| 11 | -261.7544 | 10.4226 | 1.90043 / 37.37 |  |
| 12 | -49.3992 | 17.9674 | air |  |
| 13 | 71.4261 | 24.2772 | 1.94595 / 17.98 |  |
| 14 | 151.9241 | 62.716 | air |  |
| 15 | 91.8746 | 7.8167 | 1.59282 / 68.62 |  |
| 16 | -58.8269 | 0.1991 | air |  |
| 17 | 62.227 | 13.5998 | 1.755 / 52.32 |  |
| 18 | -33.6356 | 1.3642 | 1.92286 / 20.88 |  |
| 19 | 42.0185 | 10.0087 | air |  |
| 20 | -55.8291 | 7.6745 | 1.59282 / 68.62 | asphere |
| 21 | -32.5916 | 29.7935 | air | asphere |
| 22 | 81.3501 | 10.0205 | 1.59282 / 68.62 | asphere |
| 23 | 75.4128 | 22.2443 | 1.85478 / 24.80 |  |
| 24 | -472.0872 | 121.0253 | air |  |
| 25 | -382.7288 | 2.0992 | 1.94595 / 17.98 |  |
| 26 | 63.2991 | 25.4384 | 1.82165 / 24.04 |  |
| 27 | -90.2351 | 95.0922 | air |  |
| 28 | 44.9104 | 3.3741 | 1.55032 / 75.50 |  |
| 29 | -83.2807 | 4.2131 | air |  |
| 30 | 22.9578 | 1.9086 | 1.59282 / 68.62 |  |
| 31 | 16.3004 | 10.2355 | air |  |
| 32 | -18.44 | 3.5852 | 1.84666 / 23.78 |  |
| 33 | 27.7579 | 6.5062 | 1.83481 / 42.72 |  |
| 34 | -27.5154 | 13.1871 | air |  |
| 35 | -1519.0872 | 2.5094 | 2.00178 / 19.32 |  |
| 36 | -65.8485 | 6.7082 | air |  |
| 37 | -109.2565 | 6.7829 | 1.94595 / 17.98 |  |
| 38 | -52.1787 | 13.1 | air |  |
| 39 | infinity | 32.3 | 1.51633 / 64.14 | plane plate |
| 40 | infinity | 0.5849182 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.3591752 | 5.6603425E-04 | 1.4975709E-05 | -1.3856927E-06 | 1.8159594E-08 | 7.2958194E-10 | -1.8866025E-11 | -2.3759668E-13 | 1.0021352E-14 | 4.1320237E-17 | -3.1959863E-18 | -7.626156E-21 | 7.4596275E-22 | 1.9709806E-24 | -1.3411695E-25 | -2.320915E-28 | 1.4834036E-29 | 2.7974048E-33 | -6.4095388E-34 |
| 2 | -159.77601 | 8.6892834E-04 | -1.3828619E-04 | 2.8704384E-05 | -3.9237127E-06 | 3.6668453E-07 | -2.446811E-08 | 1.1877691E-09 | -4.2243804E-11 | 1.1000307E-12 | -2.077319E-14 | 2.7772279E-16 | -2.4916923E-18 | 1.3191404E-20 | -2.7294471E-23 | 7.1718012E-27 | -7.8462265E-28 | -4.2551979E-31 | 5.4641661E-32 |
| 7 | 1309.5542 | -1.557865E-05 | 6.3175234E-07 | 8.4826264E-09 | -9.5347636E-11 | -1.8260166E-12 | 2.4626139E-15 | 1.8016357E-16 | 6.0865773E-19 | -9.5441156E-21 | -6.8476519E-23 | 2.8959588E-25 | 3.2845803E-27 | -5.0115545E-30 | -8.3800775E-32 | 4.535969E-35 | 1.1112267E-36 | -1.6162501E-40 | -6.0350145E-42 |
| 9 | 0.3957851 | -3.2858497E-05 | 3.1667815E-06 | -4.5405329E-08 | -2.8681714E-09 | 7.2906756E-11 | 1.266314E-12 | -3.7592265E-14 | -3.3716875E-16 | 1.0004674E-17 | 5.5019881E-20 | -1.5240253E-21 | -5.3289493E-24 | 1.3405058E-25 | 2.8389552E-28 | -6.3393564E-30 | -6.8069938E-33 | 1.2488262E-34 | 2.9901313E-38 |
| 20 | -1.27596123 | -1.3366986E-04 | 6.5601698E-05 | -5.0548503E-06 | -2.1466984E-07 | 6.2620165E-08 | -1.7993811E-09 | -3.309045E-10 | 2.0957271E-11 | 7.5342315E-13 | -8.8615783E-14 | -7.7543057E-18 | 1.8537081E-16 | -3.2765477E-18 | -1.8149361E-19 | 5.7856799E-21 | 4.4838089E-23 | -3.2288826E-24 | 2.8460304E-26 |
| 21 | -0.35140576 | -1.5884896E-04 | 7.1608118E-05 | -3.5638044E-06 | -2.224977E-07 | 3.7318347E-08 | 6.6531192E-11 | -2.1922562E-10 | 5.1711944E-12 | 7.1159904E-13 | -2.8647683E-14 | -1.2065288E-15 | 6.9429403E-17 | 8.9656942E-19 | -8.4206778E-20 | -2.0537544E-23 | 4.7348794E-23 | -2.171749E-25 | -8.4338153E-27 |
| 22 | 0.0520323 | 1.3354729E-04 | -1.8767328E-06 | -2.0944207E-07 | 2.5040061E-09 | 1.475491E-10 | -2.1123621E-12 | -6.9749012E-14 | 1.0779943E-15 | 2.2551113E-17 | -3.2171181E-19 | -5.1297335E-21 | 5.325643E-23 | 7.8392805E-25 | -4.2758792E-27 | -6.9941822E-29 | 8.6821785E-32 | 2.6759485E-33 | 4.6282237E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.

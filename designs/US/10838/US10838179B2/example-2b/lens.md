# Projection lens with an intermediate image, 7.46 mm, f/2.5, 135 degrees

- lens: US10838179B2/example-2b
- source: US10838179B2
- example: Example 2b in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.46
- f_number: 2.5
- half_field_deg: 67.5
- wavelength_um: 0.5876
- reading: AI

## Description

Very wide projection lens for a projector that stands close to the screen. By FUJIFILM Corporation,
from the patent "Wide-angle lens, projection lens, relay lens, projection-type display apparatus,
and relay lens unit". The rear part is a relay lens that images the small display into the lens; the
front part projects this intermediate image onto the screen. The front part is the same in examples
2a to 2c, with three relay parts that can be exchanged. Real light goes from the display to the
screen, against the order of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.5 degrees.
- Image plane: the paraxial focus, at the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.2918 | 5 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -1637.7166 | 15.5147 | air | asphere |
| 3 | 80.126 | 3.8139 | 1.58913 / 61.13 | element 2 |
| 4 | 30.291 | 4.9436 | air |  |
| 5 | 43.4922 | 2.1225 | 1.8919 / 37.13 | element 3 |
| 6 | 23.9833 | 7.0501 | air |  |
| 7 | 70.9595 | 1.7361 | 1.71299 / 53.87 | element 4 |
| 8 | 18.2324 | 8.6885 | air |  |
| 9 | 29.8905 | 3.6571 | 1.58573 / 59.7 | element 5, asphere |
| 10 | 27.8914 | 22.0721 | air | asphere |
| 11 | 48.9527 | 14.0009 | 1.804 / 46.58 | element 6 |
| 12 | -32.492 | 2 | 1.80518 / 25.46 | element 7 |
| 13 | -78.5978 | 18.2768 | air |  |
| 14 | 51.8603 | 11.1025 | 1.497 / 81.54 | element 8 |
| 15 | -23.0827 | 1.5448 | 1.84666 / 23.78 | element 9 |
| 16 | -52.9491 | 22.7616 | air |  |
| 17 | -44.7718 | 4.4646 | 1.6935 / 53.18 | element 10, asphere |
| 18 | -24.1589 | 67.6099 | air | the intermediate image lies behind this surface, asphere |
| 19 | -163.6408 | 12.9937 | 1.7725 / 49.6 | element 11 |
| 20 | -64.5328 | 115.6168 | air |  |
| 21 | 164.3957 | 7.2654 | 1.85026 / 32.27 | element 12 |
| 22 | -348.1374 | 70.0002 | air |  |
| 23 | 25.9355 | 9.911 | 1.497 / 81.54 | element 13 |
| 24 | -173.3571 | 3.6793 | 1.51742 / 52.43 | element 14 |
| 25 | 20.0589 | 4.9101 | air |  |
| 26 | infinity | 10.3563 | air | stop |
| 27 | -27.2389 | 1.1992 | 1.85478 / 24.8 | element 15 |
| 28 | 109.77 | 0.2577 | air |  |
| 29 | 178.0032 | 4.2013 | 1.497 / 81.54 | element 16 |
| 30 | -34.2999 | 0.1996 | air |  |
| 31 | 91.9048 | 5.1261 | 1.497 / 81.54 | element 17 |
| 32 | -36.0905 | 41.2675 | air |  |
| 33 | 87.7647 | 7.9994 | 1.89286 / 20.36 | element 18 |
| 34 | -264.6701 | 31.0168 | air |  |
| 35 | infinity | 29 | 1.51633 / 64.14 | prism and cover glass |
| 36 | infinity | -0.0363 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2221014805 | 5.7304737453E-04 | -5.6897061273E-06 | -4.0249849923E-07 | 1.4847850208E-08 | -3.1630909563E-11 | -7.1031422861E-12 | 9.7310993336E-14 | 1.446996118E-15 | -3.7877454409E-17 | -3.9438567779E-20 | 6.2092896389E-21 | -2.6260719097E-23 | -3.8434555784E-25 | 2.718439033E-27 |
| 2 | -16.000001648 | 8.5671590755E-04 | -1.0098974063E-04 | 1.5468968386E-05 | -1.7913823233E-06 | 1.4192118279E-07 | -7.9073572376E-09 | 3.188423403E-10 | -9.437946415E-12 | 2.0517742941E-13 | -3.2351206356E-15 | 3.5967469039E-17 | -2.6722208863E-19 | 1.190770997E-21 | -2.4079416426E-24 |
| 9 | 0 | 0 | -4.8932689363E-05 | 0 | 1.1659600714E-08 | 0 | 2.4584736304E-10 | 0 | -3.2048099681E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -4.2703972942E-05 | 0 | 7.6369345203E-09 | 0 | 3.390994365E-10 | 0 | -7.6316904201E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | -16.000006838 | -1.8352703811E-04 | 7.572481006E-05 | -9.3182164264E-06 | 3.243488733E-07 | 3.8965904404E-08 | -4.56172806E-09 | 9.3250995596E-11 | 1.1486173647E-11 | -7.7505816184E-13 | 2.1899750816E-15 | 1.3382691749E-15 | -3.4102018743E-17 | -6.7779022028E-19 | 2.76268833E-20 |
| 18 | -4.3585276537 | -2.2740815058E-04 | 8.096899211E-05 | -9.197186133E-06 | 3.9735688741E-07 | 2.682770563E-08 | -4.017178133E-09 | 1.4898900154E-10 | 5.9424137899E-12 | -7.5109893845E-13 | 1.3494742326E-14 | 1.0972162626E-15 | -4.2748739079E-17 | -3.6867006717E-19 | 2.5397005616E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed without sign | -7.46 | mm | 0.01 | printed | Example 2b in text.md |
| Bf | distance from the last lens to the image, with the prism counted as air of the same optical length | object at infinity | 50.11 | mm | 0.05 | printed | Example 2b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The air-equivalent distance from the last lens to the image is printed as Bf = 50.11 and follows
  (50.11). The image lies directly behind the last surface.
- Beams at 0, 30, 50 degrees with 80 percent of the aperture meet within 0.004 mm (rms). The picture
  has nearly no distortion: at 50 degrees the image height is 8.94, f tan w = 8.89.
- The odd terms of the aspheric surfaces use the distance from the axis, not the height with its
  sign. The patent prints KA = 1 + K.
- The text has "1.09.7700" for the radius of surface 28. It is 109.77: then the focal length 7.464
  (printed 7.46) and Bf 50.11 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.

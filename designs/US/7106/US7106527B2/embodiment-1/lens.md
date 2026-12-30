# Folded camera lens with a front lens and 4 freeform mirrors in one block, 47 x 36 degrees

- lens: US7106527B2/embodiment-1
- source: US7106527B2
- example: numerical example, tables 1 to 3
- type: camera lens, folded
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 28.4
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens for a small sensor. A small positive lens stands in front of the stop and flattens
the picture. Behind it comes a block with four curved mirrors inside. The mirrors are tilted and
have no axis of symmetry, only a plane. By Canon, from the patent "Image-forming optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 3, diameter 1.2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 23.4), (0, -23.4), (18, 0), (18, 23.4), (18,
  -23.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Rays are aimed at the stop.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 4.226 | 0.5 | 1.49384 / 57.2 | surface 1 in the patent |
| 2 | sphere | 17.934 | 0.25 | air | surface 2 in the patent |
| 3 | sphere | infinity | 0.25 | air | stop, surface 3 in the patent |
| 4 | XY polynomial | infinity | 6.99 | 1.53199 / 55.8 | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -3.290598 | mirror | mirror inside the prism, surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 10.4145306 | mirror | mirror inside the prism, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -3.5164666 | mirror | mirror inside the prism, surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 3.8915548 | mirror | mirror inside the prism, surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2.28 | air | surface 9 in the patent |
| 15 | sphere | infinity | 0.45 | 1.49541 / 75 | surface 10 in the patent |
| 16 | sphere | infinity | 0.3 | 1.51805 | surface 11 in the patent |
| 17 | sphere | infinity | 0.7 | air | surface 12 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0150434 | -0.0370002 | 0.0283137 | -0.0249591 | 0.0330601 | 0.0749181 |
| x^0 y^2 | 0.0242783 | -0.0515623 | -0.00308548 | -0.0354728 | 0.00339623 | 0.066861 |
| x^2 y^1 | -0.0478818 | 0.00156724 | -0.00383709 | 0.00191466 | 0.00232454 | 0.0285831 |
| x^0 y^3 | 0.027 | -0.00112867 | -0.00315599 | -8.295170E-05 | 8.283990E-04 | -0.00376518 |
| x^4 y^0 | -0.00601777 | -3.168430E-04 | -5.823820E-04 | 1.613640E-05 | 1.882230E-04 | 0.00792092 |
| x^2 y^2 | -0.00864771 | -6.377480E-04 | -5.634950E-04 | 6.269540E-05 | 2.159080E-04 | 0.0172238 |
| x^0 y^4 | -0.013575 | -3.781870E-04 | -8.907840E-04 | -3.965500E-05 | 4.283270E-04 | 0.0130913 |
| x^4 y^1 | -0.00971302 | -8.201260E-05 | -1.544430E-04 | -1.050750E-04 | -1.038360E-04 | -0.0016509 |
| x^2 y^3 | -0.01 | -4.153960E-05 | -3.084660E-04 | -2.100380E-05 | -8.124480E-05 | -3.942340E-04 |
| x^0 y^5 | 0.00867162 | -7.381210E-05 | -2.671340E-04 | -1.928290E-05 | 5.882210E-06 | -8.429690E-04 |
| x^6 y^0 | 0.0038463 | 3.732200E-05 | 8.385740E-05 | -2.936220E-05 | -1.600750E-05 | -8.253680E-04 |
| x^4 y^2 | 0.00217084 | 4.184440E-05 | 1.547480E-04 | -1.089250E-04 | -6.365930E-05 | -0.00155289 |
| x^2 y^4 | 0.008 | -4.420290E-05 | -9.199190E-05 | -1.788330E-05 | -4.264900E-05 | 0.00133488 |
| x^0 y^6 | -0.00148061 | -2.016850E-05 | -3.404790E-05 | -4.461000E-06 | -1.429010E-05 | 0.00117537 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 22.043 | 0 | 0 | decenter first |
| 7 | 0 | 1.3324281 | 47.169 | 0 | 0 | decenter first |
| 9 | 0 | -4.8841941 | 3.131 | 0 | 0 | decenter first |
| 11 | 0 | -1.4203037 | -47.168 | 0 | 0 | decenter first |
| 13 | 0 | 1.8291531 | -25.175 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 23.4) and (0, -23.4) | 2.0 | mm | 0.1 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (18, 0) | 1.5 | mm | 0.075 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The lines of the coefficients are broken in the text, so some numbers stand behind the next
  name. They were put back in the order of the names, and the trace confirms it.
- The Abbe number of the second filter is printed 0, which means that it is not known. It is left
  out.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.005 to 0.009 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.

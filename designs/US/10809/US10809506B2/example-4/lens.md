# Ultra-short-throw projection lens with three mirrors, f/2.4, example 4

- lens: US10809506B2/example-4
- source: US10809506B2
- example: Tables 14 to 17 in text.md
- type: projection lens with mirror
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -4.3
- f_number: 2.4
- half_field_deg: 71.3
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a screen 465.7 to 768.7 mm away, six lenses behind three aspheric mirrors, two
of them the same face. A real picture lies between the lenses and the mirrors. By FUJIFILM
Corporation, from the patent "Imaging optical system, projection display device, and imaging
apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.3 degrees.
- Image: surface 18, plane.

| position | focal length | object distance | d1 | d2 | d3 | d7 |
|---|---|---|---|---|---|---|
| 1 | -4.3 | 580 | -64.474 | 64.474 | -77.509 | -25.171 |
| 2 | -4.2593 | 465.7 | -64.679 | 64.679 | -77.68 | -25.001 |
| 3 | -4.3432 | 768.7 | -64.276 | 64.276 | -77.342 | -25.338 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -56.19 | d1 | mirror | mirror 1 |
| 2 | even asphere | -49.21 | d2 | mirror | mirror 2 |
| 3 | even asphere | -56.19 | d3 | mirror | mirror 3 |
| 4 | sphere | 50.6514 | -1.5005 | 1.8919 / 37.13 | element 1 |
| 5 | sphere | -105.025 | -3.3812 | air |  |
| 6 | sphere | 45.6015 | -4.1824 | 1.48749 / 70.24 | element 2 |
| 7 | sphere | 19.6223 | d7 | air |  |
| 8 | sphere | -50.8901 | -5.3322 | 1.56732 / 42.82 | element 3 |
| 9 | sphere | 61.3088 | -10.6955 | air |  |
| 10 | sphere | infinity | -11.7386 | air | stop |
| 11 | sphere | -65.8624 | -4.9523 | 1.497 / 81.61 | element 4 |
| 12 | sphere | 24.276 | -1.2001 | 1.80518 / 25.42 | cemented, element 5 |
| 13 | sphere | 104.1112 | -30 | air |  |
| 14 | sphere | -67.3837 | -5.5462 | 1.6516 / 58.55 | element 6 |
| 15 | sphere | 73.6806 | -12 | air |  |
| 16 | sphere | infinity | -26.05 | 1.5168 / 64.2 | prism |
| 17 | sphere | infinity | -0.2023 | air |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6076695396 | 3.944221210267E-07 | -4.169951992823E-07 | 5.393468241614E-08 | -3.634259326094E-09 | 9.643643063214E-11 | 4.286587913897E-13 | -7.044195654675E-14 | 7.819964846115E-16 | 1.58202637898E-17 | -3.080992623918E-19 | -1.133238595536E-21 | 4.180920329573E-23 | -1.172837576461E-26 | -1.88993218653E-27 |
| 2 | 2.4506584053 | -5.339668838777E-05 | 3.720560525009E-05 | -5.450647646924E-06 | 5.773152441655E-07 | -2.130869205051E-08 | -1.329825716005E-09 | 1.484226598521E-10 | -1.829715792622E-12 | -2.642303629467E-13 | 8.270732942295E-15 | 1.817034929865E-16 | -8.658387209083E-18 | -3.592032671207E-20 | 2.945041037161E-21 |
| 3 | -0.6076695396 | 3.944221210267E-07 | -4.169951992823E-07 | 5.393468241614E-08 | -3.634259326094E-09 | 9.643643063214E-11 | 4.286587913897E-13 | -7.044195654675E-14 | 7.819964846115E-16 | 1.58202637898E-17 | -3.080992623918E-19 | -1.133238595536E-21 | 4.180920329573E-23 | -1.172837576461E-26 | -1.88993218653E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -4.3 | mm | 0.02 | printed | Tables 14 to 17 in text.md |
| image_1 | distance of the image from the last surface | position 1 | -0.2023 | mm | 0.005 | printed | Tables 14 to 17 in text.md |
| image_2 | distance of the image from the last surface | position 2 | -0.2023 | mm | 0.005 | printed | Tables 14 to 17 in text.md |
| image_3 | distance of the image from the last surface | position 3 | -0.2023 | mm | 0.005 | printed | Tables 14 to 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 3 are the same mirror, met twice.
- The picture lies only on one side of the axis: display points from about 2 to 12.5 mm from the
  axis are used.
- Two radii restored by calculation. The patent prints 53.9872 for the mirrors 1 and 3 and 56.2357
  for mirror 2, a copy of example 1. With them the focal length is 3.83 mm (printed 4.30), the image
  lies 1.3 mm off and the picture is blurred by 30 to 170 mm on the screen. With 56.19 and 49.21 the
  focal length, the image at all three distances and the angle of view follow, and the picture is
  sharp to 1 to 4 mm up to 12 mm from the axis. The first value is good to about 0.02, the second to
  about 0.1.
- The patent prints the focal length 4.3 mm; because of the picture between lenses and mirrors it is
  negative by calculation. Field angle 2ω = 142.6 degrees at 580 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

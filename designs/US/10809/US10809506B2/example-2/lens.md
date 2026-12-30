# Ultra-short-throw projection lens with three mirrors, f/2.4, example 2

- lens: US10809506B2/example-2
- source: US10809506B2
- example: Tables 5 to 8 in text.md
- type: projection lens with mirror
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -4.31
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

| position | focal length | object distance | d1 | d2 | d3 | d9 |
|---|---|---|---|---|---|---|
| 1 | -4.31 | 580 | -64.3685 | 64.3685 | -82.4967 | -4.269 |
| 2 | -4.2586 | 465.7 | -64.6623 | 64.6623 | -82.409 | -4.3568 |
| 3 | -4.3546 | 768.7 | -64.0776 | 64.0776 | -82.5849 | -4.1808 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -56.0609 | d1 | mirror | mirror 1 |
| 2 | even asphere | -54.4207 | d2 | mirror | mirror 2 |
| 3 | even asphere | -56.0609 | d3 | mirror | mirror 3 |
| 4 | sphere | 138.3314 | -1.5007 | 1.80518 / 25.42 | element 1 |
| 5 | sphere | -37.704 | -2.2927 | air |  |
| 6 | sphere | 26.3535 | -2.4872 | 1.48749 / 70.44 | element 2 |
| 7 | sphere | 18.6161 | -5.3868 | air |  |
| 8 | sphere | -36.7009 | -3.9411 | 1.62588 / 35.7 | element 3 |
| 9 | sphere | 43.2626 | d9 | air |  |
| 10 | sphere | infinity | -17.68 | air | stop |
| 11 | sphere | -65.1918 | -6.0112 | 1.497 / 81.61 | element 4 |
| 12 | sphere | 16.1174 | -1.5809 | 1.80518 / 25.42 | cemented, element 5 |
| 13 | sphere | 50.9478 | -12.4039 | air |  |
| 14 | sphere | -310.6279 | -4.9931 | 1.804 / 46.53 | element 6 |
| 15 | sphere | 40.2969 | -12 | air |  |
| 16 | sphere | infinity | -26.05 | 1.5168 / 64.2 | prism |
| 17 | sphere | infinity | -0.1842 | air |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6220312544 | 2.667241776747E-06 | -7.770521214669E-07 | 7.124291038889E-08 | -3.429422457431E-09 | 5.631547824549E-11 | 1.181267721498E-12 | -5.454391476735E-14 | 2.407555008628E-16 | 1.467562525986E-17 | -1.692365486226E-19 | -1.518392901347E-21 | 2.704228514735E-23 | 4.13128495571E-26 | -1.392059836099E-27 |
| 2 | 3.2022808042 | -2.968641047861E-05 | 1.773442406997E-05 | -9.169489138115E-07 | 1.510055323918E-07 | -1.590177957984E-08 | 4.514706827564E-10 | 5.15514761499E-11 | -3.519594675817E-12 | -2.494268998731E-14 | 6.174030209701E-15 | -5.249593013026E-17 | -4.147393823072E-18 | 4.602491487081E-20 | 8.637143700878E-22 |
| 3 | -0.6220312544 | 2.667241776747E-06 | -7.770521214669E-07 | 7.124291038889E-08 | -3.429422457431E-09 | 5.631547824549E-11 | 1.181267721498E-12 | -5.454391476735E-14 | 2.407555008628E-16 | 1.467562525986E-17 | -1.692365486226E-19 | -1.518392901347E-21 | 2.704228514735E-23 | 4.13128495571E-26 | -1.392059836099E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -4.31 | mm | 0.015 | printed | Tables 5 to 8 in text.md |
| image_1 | distance of the image from the last surface | position 1 | -0.1842 | mm | 0.005 | printed | Tables 5 to 8 in text.md |
| image_2 | distance of the image from the last surface | position 2 | -0.1842 | mm | 0.005 | printed | Tables 5 to 8 in text.md |
| image_3 | distance of the image from the last surface | position 3 | -0.1842 | mm | 0.005 | printed | Tables 5 to 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 3 are the same mirror, met twice.
- The picture lies only on one side of the axis: display points from about 2 to 12.5 mm from the
  axis are used.
- The patent prints the focal length 4.31 mm; because of the picture between lenses and mirrors it
  is negative by calculation. Field angle 2ω = 142.6 degrees at 580 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

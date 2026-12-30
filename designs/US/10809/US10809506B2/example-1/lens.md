# Ultra-short-throw projection lens with three mirrors, f/2.42, example 1

- lens: US10809506B2/example-1
- source: US10809506B2
- example: Tables 1 to 4 in text.md
- type: projection lens with mirror
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -4.32
- f_number: 2.42
- half_field_deg: 71.2
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a screen 465.7 to 768.7 mm away, five lenses behind three aspheric mirrors, two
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.2 degrees.
- Image: surface 16, plane.

| position | focal length | object distance | d1 | d2 | d3 | d5 |
|---|---|---|---|---|---|---|
| 1 | -4.32 | 580 | -61.722 | 61.722 | -77.8314 | -5.0184 |
| 2 | -4.2778 | 465.7 | -61.9333 | 61.9333 | -77.8453 | -5.0044 |
| 3 | -4.3615 | 768.7 | -61.5121 | 61.5121 | -77.8172 | -5.0325 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -53.9872 | d1 | mirror | mirror 1 |
| 2 | even asphere | -56.2357 | d2 | mirror | mirror 2 |
| 3 | even asphere | -53.9872 | d3 | mirror | mirror 3 |
| 4 | even asphere | -49.9185 | -5.7598 | 1.68948 / 31.02 | element 1 |
| 5 | even asphere | -15.5012 | d5 | air |  |
| 6 | sphere | -27.0474 | -3.849 | 1.60562 / 43.71 | element 2 |
| 7 | sphere | 27.2274 | -2.1206 | air |  |
| 8 | sphere | infinity | -15.2563 | air | stop |
| 9 | sphere | -60.7265 | -7.1712 | 1.497 / 81.61 | element 3 |
| 10 | sphere | 13.2828 | -5.265 | 1.8 / 29.84 | cemented, element 4 |
| 11 | sphere | 34.4251 | -6.9681 | air |  |
| 12 | sphere | -191.0862 | -5.8448 | 1.62041 / 60.29 | element 5 |
| 13 | sphere | 33.5192 | -12 | air |  |
| 14 | sphere | infinity | -26.05 | 1.5168 / 64.2 | prism |
| 15 | sphere | infinity | -0.2018 | air |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.5935412268 | 5.793554312417E-06 | -1.11905263501E-06 | 9.131794404335E-08 | -3.92841380974E-09 | 4.862338573163E-11 | 1.853489933057E-12 | -6.320621987211E-14 | 4.448647087563E-17 | 2.039530617831E-17 | -1.727603440924E-19 | -2.687917378254E-21 | 3.547539012094E-23 | 1.190489190506E-25 | -2.269917198121E-27 |
| 2 | 3.5885933888 | -1.387826329886E-05 | 1.657330865179E-05 | -7.644385502407E-07 | 1.158898366067E-07 | -1.167919711992E-08 | 4.30130651286E-10 | 3.140851347076E-11 | -3.004305215522E-12 | 1.605901356648E-14 | 4.878636417291E-15 | -9.512880942238E-17 | -2.731408388446E-18 | 6.446878783079E-20 | 2.585560664132E-22 |
| 3 | -0.5935412268 | 5.793554312417E-06 | -1.11905263501E-06 | 9.131794404335E-08 | -3.92841380974E-09 | 4.862338573163E-11 | 1.853489933057E-12 | -6.320621987211E-14 | 4.448647087563E-17 | 2.039530617831E-17 | -1.727603440924E-19 | -2.687917378254E-21 | 3.547539012094E-23 | 1.190489190506E-25 | -2.269917198121E-27 |
| 4 | 0 | 0 | 1.219596474307E-05 | 0 | 1.123666572218E-07 | 0 | -9.457086944538E-09 | 0 | 2.666421874018E-10 | 0 | -3.382454813996E-12 | 0 | 1.703476935049E-14 | 0 | 0 |
| 5 | 0 | 0 | 3.705330434447E-05 | 0 | -1.599207418122E-07 | 0 | 2.706003588225E-09 | 0 | -1.052376551836E-11 | 0 | 1.84666788566E-13 | 0 | -3.576362417759E-16 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -4.32 | mm | 0.015 | printed | Tables 1 to 4 in text.md |
| image_1 | distance of the image from the last surface | position 1 | -0.2018 | mm | 0.005 | printed | Tables 1 to 4 in text.md |
| image_2 | distance of the image from the last surface | position 2 | -0.2018 | mm | 0.005 | printed | Tables 1 to 4 in text.md |
| image_3 | distance of the image from the last surface | position 3 | -0.2018 | mm | 0.005 | printed | Tables 1 to 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 3 are the same mirror, met twice.
- The picture lies only on one side of the axis: display points from about 2 to 12.5 mm from the
  axis are used.
- The patent prints the focal length 4.32 mm; because of the picture between lenses and mirrors it
  is negative by calculation. Field angle 2ω = 142.4 degrees at 580 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

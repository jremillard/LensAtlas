# Projection system with a curved mirror, 16 lenses

- lens: US9195037B2/example-2
- source: US9195037B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Fujifilm, from the patent "Projection
display apparatus". 16 lenses make a real image of the display. A curved aspheric mirror behind them
enlarges it on the screen. All surfaces share one axis, and the display lies beside it. The table
runs from the display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.2276 from surface 1.
- Stop: surface 19, diameter 29.9.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 3.4 | air |  |
| 3 | sphere | infinity | 29 | 1.5168 / 64.2 | plane plate |
| 4 | sphere | infinity | 10 | air |  |
| 5 | sphere | 108.338 | 2.23 | 1.59522 / 67.7 |  |
| 6 | sphere | 374.719 | 0.2 | air |  |
| 7 | even asphere | 32.939 | 4.05 | 1.491 / 57.6 |  |
| 8 | even asphere | 52.206 | 0.2 | air |  |
| 9 | sphere | 33.312 | 1.65 | 1.834 / 37.2 |  |
| 10 | sphere | 20.533 | 13.35 | 1.497 / 81.5 |  |
| 11 | sphere | -42.954 | 0.2 | air |  |
| 12 | even asphere | 91.446 | 4.13 | 1.51007 / 56.2 |  |
| 13 | even asphere | -5767.549 | 1.58 | air |  |
| 14 | sphere | -103.85 | 2.25 | 1.834 / 37.2 |  |
| 15 | sphere | 20.171 | 8.31 | 1.497 / 81.5 |  |
| 16 | sphere | -220.492 | 17 | air |  |
| 17 | sphere | 296.647 | 9.32 | 1.5168 / 64.2 |  |
| 18 | sphere | -30.194 | 2.93 | air |  |
| 19 | sphere | 68.633 | 0 | air | stop |
| 20 | sphere | 68.633 | 3.58 | 1.804 / 46.6 |  |
| 21 | sphere | 119.796 | 10.2 | air |  |
| 22 | sphere | 30.976 | 4.97 | 1.58144 / 40.8 |  |
| 23 | sphere | -10409.671 | 0.32 | air |  |
| 24 | sphere | -320.321 | 2.25 | 1.59522 / 67.7 |  |
| 25 | sphere | 23.065 | 6.16 | 1.51742 / 52.2 |  |
| 26 | sphere | -56.26 | 0.2 | air |  |
| 27 | sphere | -106.121 | 2.7 | 1.713 / 53.9 |  |
| 28 | sphere | 25.73 | 13.65 | air |  |
| 29 | sphere | -14.993 | 3.3 | 1.80518 / 25.5 |  |
| 30 | sphere | -32.438 | 2.96 | air |  |
| 31 | even asphere | -12.085 | 5 | 1.491 / 57.6 |  |
| 32 | even asphere | -9.493 | 10.66 | air |  |
| 33 | even asphere | -17.305 | 5 | 1.491 / 57.6 |  |
| 34 | even asphere | infinity | 58.17 | air |  |
| 35 | even asphere | 116.759 | -550 | mirror |  |
| 36 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0.1120512 | -2.7642282E-05 | 4.1506921E-06 | 1.4287405E-07 | 4.8228529E-09 | -2.8984265E-11 | 3.6697573E-12 | -1.7189564E-14 | -9.8699816E-15 | 1.0021567E-16 | -8.0860024E-19 | 5.9605732E-20 | -6.6425667E-22 | 8.3169438E-23 | 9.0820391E-24 | 1.6907817E-25 | -2.8451865E-27 | 4.092333E-28 | -1.3911929E-29 |
| 8 | 0.7808375 | -3.2215817E-05 | 6.3837274E-06 | 8.1235352E-08 | 4.3173306E-09 | 1.5674184E-10 | -4.5578001E-12 | -5.1364571E-13 | -2.2815624E-15 | 1.6901044E-16 | 7.2785521E-20 | -3.0184468E-19 | -1.1913854E-20 | -9.3805652E-23 | -4.2816826E-24 | -2.2882864E-25 | 5.639682E-27 | 4.099E-28 | 3.0408386E-29 |
| 12 | -140.05126 | -1.1266301E-05 | -2.0142854E-05 | 5.1733386E-07 | -3.3879745E-07 | 7.1567658E-10 | 4.0252826E-09 | -3.3079582E-10 | -5.435268E-12 | 1.5264413E-12 | -1.0817036E-14 | -2.1730225E-15 | 6.0374854E-17 | -1.2594815E-17 | -6.2360886E-19 | 1.8397931E-19 | -7.1439854E-21 | -4.5103534E-23 | 4.4848438E-24 |
| 13 | -81181.287 | -1.2110943E-05 | -3.2129872E-05 | -1.31559E-06 | 1.6319E-07 | -1.795554E-08 | 2.8429822E-09 | -4.6691738E-10 | 3.2382295E-11 | -3.531612E-13 | 1.6128776E-14 | -2.6915575E-15 | -4.105507E-16 | 2.5098136E-17 | 8.2237744E-19 | 7.9045845E-20 | -1.6645209E-20 | 7.0394403E-22 | -9.2800074E-24 |
| 31 | -1.93836372 | -1.7441709E-04 | 1.2240574E-04 | -3.0571131E-05 | 5.133549E-06 | -2.506043E-07 | -5.6856519E-09 | -1.8702061E-10 | 9.3872715E-11 | 1.5084944E-14 | -3.0725297E-13 | -4.5465289E-15 | 4.1286695E-16 | 3.4460281E-17 | 2.0362615E-18 | -2.7507895E-19 | -6.5104551E-22 | 5.3108734E-22 | -1.1092153E-23 |
| 32 | -1.53547418 | -2.7566899E-04 | 8.3208999E-05 | -1.8059802E-05 | 3.1024241E-06 | -2.1357884E-07 | 8.3295576E-09 | -4.6901881E-11 | -1.2183828E-11 | -1.3897286E-12 | 1.2842027E-13 | 3.7663435E-15 | -3.9948316E-16 | -7.8494048E-18 | 8.8334662E-19 | -4.3927542E-23 | -7.6963532E-22 | 6.3912543E-24 | 1.5003878E-25 |
| 33 | -7.894634 | -1.6810879E-03 | -1.8488644E-05 | 4.3341785E-07 | -1.8569265E-08 | 4.6032655E-09 | -5.0250177E-11 | 2.2115315E-12 | 1.5116605E-14 | -1.3352967E-15 | -1.9627431E-17 | -7.7395412E-20 | -3.1519314E-21 | -1.1742307E-22 | -6.2678669E-24 | -8.2449271E-24 | -3.4105454E-26 | -2.4613239E-27 | -1.4301654E-28 |
| 34 | 0 | -1.2028804E-03 | -2.0332496E-05 | 1.5345859E-06 | -1.230608E-08 | -7.0890629E-10 | 1.0646088E-11 | 1.9626994E-13 | 6.9491745E-15 | -1.8044016E-16 | -7.6259637E-18 | 1.1063252E-20 | -1.5459781E-21 | 3.3576486E-23 | -2.1117277E-25 | 1.4247713E-27 | 6.2165222E-28 | 1.7314458E-28 | 6.9174359E-31 |
| 35 | -1.95919084 | -6.3120648E-06 | -3.9208006E-07 | 6.0851096E-08 | -3.0382339E-09 | 6.4191605E-11 | -6.193895E-13 | 1.8173441E-15 | 5.4703492E-18 | 1.1866449E-19 | -2.0695731E-21 | -1.5037933E-23 | 6.256377E-25 | -4.1812048E-27 | -3.5974904E-29 | 5.9497653E-31 | -1.9332075E-33 | -5.2227263E-36 | 2.8528077E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dd | length of the lens group: sum of the thicknesses from the first curved surface to the last lens surface |  | 138.34 | mm | 0.02 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- The diameter of the stop is given in the text.
- The patent does not print where the display lies. Its distance was calculated from the paraxial
  image on the screen.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.

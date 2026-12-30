# Lithography lens with a concave mirror, 157 nm, NA 0.8

- lens: US6646718B2/table-8
- source: US6646718B2
- example: Table 8, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.8
- wavelength_um: 0.15713
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Projection objective having adjacently mounted aspheric lens surfaces". Two plane mirrors send the
light to a concave mirror and back. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.1 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 34 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.16.
- Field: image heights up to 11.54.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.1 | air |  |
| 2 | sphere | 276.72475738 | 40 | 1.5597099 |  |
| 3 | even asphere | 1413.944109416 | 95 | air |  |
| 4 | sphere | infinity | -11 | mirror | plane mirror |
| 5 | sphere | infinity | -433.237005445 | air |  |
| 6 | sphere | 195.924336384 | -17.295305525 | 1.5597099 |  |
| 7 | sphere | 467.658808527 | -40.841112468 | air |  |
| 8 | sphere | 241.385736441 | -15.977235467 | 1.5597099 |  |
| 9 | even asphere | 857.2117274 | -21.649331094 | air |  |
| 10 | sphere | infinity | -1e-05 | air |  |
| 11 | sphere | 253.074839896 | 21.649331094 | mirror | concave mirror |
| 12 | even asphere | 857.2117274 | 15.977235467 | 1.5597099 |  |
| 13 | sphere | 241.385736441 | 40.841112468 | air |  |
| 14 | sphere | 467.658808527 | 17.295305525 | 1.5597099 |  |
| 15 | sphere | 195.924336384 | 419.981357165 | air |  |
| 16 | sphere | infinity | 6.25565828 | air |  |
| 17 | sphere | infinity | -42.609155219 | mirror | plane mirror |
| 18 | sphere | infinity | -67.449547115 | air |  |
| 19 | sphere | -432.544479547 | -37.784311058 | 1.5597099 |  |
| 20 | sphere | 522.188532471 | -113.756133662 | air |  |
| 21 | sphere | 263.167605725 | -33.768525968 | 1.5597099 |  |
| 22 | even asphere | 291.940616829 | -14.536591424 | air |  |
| 23 | even asphere | -589.642961222 | -20.449887046 | 1.5597099 |  |
| 24 | sphere | 5539.698828792 | -443.944079795 | air |  |
| 25 | sphere | -221.780582003 | -9 | 1.5597099 |  |
| 26 | sphere | -153.071443064 | -22.790060084 | air |  |
| 27 | sphere | -309.446967518 | -38.542735318 | 1.5597099 |  |
| 28 | sphere | 2660.227900099 | -0.100022286 | air |  |
| 29 | sphere | -23655.354584194 | -12.899131182 | 1.5597099 |  |
| 30 | sphere | 1473.189213176 | -9.318886362 | air |  |
| 31 | sphere | 652.136459374 | -16.359499814 | 1.5597099 |  |
| 32 | sphere | 446.489459129 | -0.1 | air |  |
| 33 | sphere | -174.59350705 | -25.90031378 | 1.5597099 |  |
| 34 | even asphere | -392.239615259 | -14.064505431 | air |  |
| 35 | sphere | infinity | -2.045119392 | air | stop |
| 36 | sphere | -7497.306838492 | -16.759051656 | 1.5597099 |  |
| 37 | sphere | -318.210831711 | -8.891640764 | air |  |
| 38 | sphere | -428.724465129 | -41.295806263 | 1.5597099 |  |
| 39 | even asphere | -3290.097860119 | -7.377912006 | air |  |
| 40 | sphere | -721.012739719 | -33.927118706 | 1.5597099 |  |
| 41 | sphere | 272.650872353 | -6.871397517 | air |  |
| 42 | sphere | -131.257556743 | -38.826450065 | 1.5597099 |  |
| 43 | even asphere | -632.112566477 | -4.409527396 | air |  |
| 44 | even asphere | -342.127616157 | -37.346293509 | 1.5597099 |  |
| 45 | sphere | -449.261078744 | -4.859754445 | air |  |
| 46 | sphere | -144.034814702 | -34.792179308 | 1.5597099 |  |
| 47 | even asphere | 751.263321098 | -11.999872684 | air |  |
| 48 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.1 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.90231706E-09 | 3.08634889E-14 | -9.53005325E-19 | -6.06316417E-24 | 6.11462814E-28 | -8.64346302E-32 |
| 9 | 0 | 5.33460884E-09 | -9.73867225E-14 | 3.28422058E-18 | -1.50550421E-22 | 0 | 0 |
| 12 | 0 | 5.33460884E-09 | -9.73867225E-14 | 3.28422058E-18 | -1.50550421E-22 | 0 | 0 |
| 22 | 0 | -2.42569449E-09 | -3.96137865E-14 | 2.47855149E-18 | -7.95092779E-23 | 0 | 0 |
| 23 | 0 | 6.74111232E-09 | 2.57289693E-14 | 2.8130902E-18 | -6.70057831E-23 | -5.06272344E-28 | 4.81282974E-32 |
| 34 | 0 | -2.28889624E-08 | 1.88390559E-14 | -2.86010656E-17 | 3.18575336E-21 | -1.45886017E-25 | 1.08492931E-29 |
| 39 | 0 | -3.40212872E-08 | 1.08008877E-12 | -4.33814531E-17 | 7.40125614E-21 | -5.66856812E-25 | 0 |
| 43 | 0 | 3.15395039E-08 | -4.30010133E-12 | -3.11663337E-16 | 3.64089769E-20 | -1.06073268E-24 | 0 |
| 44 | 0 | 2.16574623E-08 | 6.67182801E-13 | -4.46519932E-16 | 3.71571535E-20 | 0 | 0 |
| 47 | 0 | -2.15121397E-08 | 1.65301726E-11 | 5.03883747E-15 | -1.03441815E-17 | 6.29122773E-21 | -1.44097714E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. Lenses of this kind have parallel middle rays on the
  image side. With the stop at surface 35 they reach the image nearly straight, so that is the best
  guess.
- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Field: 7 mm x 22 mm on the wafer. Half the diagonal is 11.54 mm.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Stop: neither text nor table marks it. Surface 35 is a plane without glass in the second part,
  where the light beam is widest, so it is taken.
- Magnification: not printed. It is calculated from the table.
- With NA 0.8 the path difference on the axis is 0.01 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.

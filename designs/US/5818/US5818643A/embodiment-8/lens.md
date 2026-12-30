# Optical disc objective with movable collimator, 3 elements, NA 0.604

- lens: US5818643A/embodiment-8
- source: US5818643A
- example: Embodiment 8 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 4.567 to 6.128
- numerical_aperture: 0.375 to 0.604
- wavelength_um: 0.65
- reading: AI

## Description

An objective for optical discs of different thickness, by Mahk Co., Ltd. from the patent "Optical
objective lens system with variable disk thickness feature". Two lenses in front of the aspheric
objective move along the axis, so that the light is sharp behind 0.5 to 1.2 mm of plastic. The table
gives four discs.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: behind surface 4, at the distance s4 in the table, as printed in the patent.
- Aperture: numerical aperture at the specimen, see the table.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d4 | d6 | d7 | s4 | numerical aperture |
|---|---|---|---|---|---|---|---|
| 1 | 4.567 | 22.95 | 3.73 | 2.162 | 0.5 | 1.73 | 0.112 |
| 2 | 4.841 | 21.68 | 5 | 2.144 | 0.6 | 3 | 0.117 |
| 3 | 5.094 | 20.63 | 6.05 | 2.122 | 0.7 | 4.05 | 0.121 |
| 4 | 6.128 | 17.24 | 9.44 | 1.962 | 1.2 | 7.44 | 0.085 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150 | 1.5 | 1.82793 | element 1 |
| 2 | -25 | 0.1 | air |  |
| 3 | -100 | 1.5 | 1.82793 | element 2 |
| 4 | -33 | d4 | air |  |
| 5 | 2.75 | 3.6 | 1.49936 | element 3, asphere |
| 6 | -6.931 | d6 | air | asphere |
| 7 | infinity | d7 | 1.57747 | disc |
| 8 | infinity | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.877156 | 2.1068E-03 | 4.69606E-05 | 7.99174E-07 | 1.73782E-07 | 7.84965E-09 | -4.89508E-11 | -1.93707E-10 | -6.59082E-11 |
| 6 | -30.0545 | 7.0258E-04 | 4.60027E-05 | -7.33258E-06 | -1.96496E-06 | -3.67224E-07 | -2.62505E-08 | 8.38902E-09 | 9.39881E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.567 | mm | 0.0183 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 4.841 | mm | 0.0194 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 5.094 | mm | 0.0204 | printed | Embodiment 8 in text.md |
| f_4 | focal length | position 4 | 6.128 | mm | 0.0245 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the laser diode; the numerical aperture in the table is the printed one on its side.
- The four positions are discs of 0.5, 0.6, 0.7 and 1.2 mm. The light is focused again by moving the
  first two lenses along the axis; the distance to the light source is printed for each disc.
- The printed numerical apertures at the disc are 0.604, 0.6, 0.596, 0.375. The diaphragm lies 2 mm
  in front of surface 5; the text uses it for the disc of 1.2 mm and the full opening of the
  objective for the others.
- Check with real rays: at the back of the disc all rays of the printed aperture miss the axis by at
  most 2.5 µm, for all four discs.
- The first two lenses have a focal length of 22.746 in print and 22.63 from the table, and the
  light focuses 4.5 µm in front of the back of the disc for all four discs. One digit of the table
  may be misprinted; it could not be found.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Optical disc objective with movable collimator, 2 elements, NA 0.604

- lens: US5818643A/embodiment-2
- source: US5818643A
- example: Embodiment 2 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 4.39 to 6.484
- numerical_aperture: 0.375 to 0.604
- wavelength_um: 0.65
- reading: AI

## Description

An objective for optical discs of different thickness, by Mahk Co., Ltd. from the patent "Optical
objective lens system with variable disk thickness feature". A lens in front of the aspheric
objective moves along the axis, so that the light is sharp behind 0.5 to 1.2 mm of plastic. The
table gives four discs.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: behind surface 2, at the distance s2 in the table, as printed in the patent.
- Aperture: numerical aperture at the specimen, see the table.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d2 | d4 | d5 | s2 | numerical aperture |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 32.38 | 2.69 | 2.16 | 0.5 | 0.69 | 0.082 |
| 2 | 4.744 | 30.07 | 5 | 2.142 | 0.6 | 3 | 0.087 |
| 3 | 5.07 | 28.23 | 6.84 | 2.12 | 0.7 | 4.84 | 0.091 |
| 4 | 6.484 | 22.39 | 12.68 | 1.962 | 1.2 | 10.68 | 0.066 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 2 | 1.82793 | element 1 |
| 2 | -33 | d2 | air |  |
| 3 | 2.75 | 3.6 | 1.49936 | element 2, asphere |
| 4 | -6.931 | d4 | air | asphere |
| 5 | infinity | d5 | 1.57747 | disc |
| 6 | infinity | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.877156 | 2.1068E-03 | 4.69606E-05 | 7.99174E-07 | 1.73782E-07 | 7.84965E-09 | -4.89508E-11 | -1.93707E-10 | -6.59082E-11 |
| 4 | -30.0545 | 7.0258E-04 | 4.60027E-05 | -7.33258E-06 | -1.96496E-06 | -3.67224E-07 | -2.62505E-08 | 8.38902E-09 | 9.39881E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 4.744 | mm | 0.019 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 5.07 | mm | 0.0203 | printed | Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 6.484 | mm | 0.0259 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the laser diode; the numerical aperture in the table is the printed one on its side.
- The four positions are discs of 0.5, 0.6, 0.7 and 1.2 mm. The light is focused again by moving the
  first lens along the axis; the distance to the light source is printed for each disc.
- The printed numerical apertures at the disc are 0.604, 0.6, 0.596, 0.375. The diaphragm lies 2 mm
  in front of surface 3; the text uses it for the disc of 1.2 mm and the full opening of the
  objective for the others.
- Check with real rays: at the back of the disc all rays of the printed aperture miss the axis by at
  most 0.2 µm, for all four discs.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Optical disc objective with movable collimator, 2 elements, NA 0.606

- lens: US5818643A/embodiment-7
- source: US5818643A
- example: Embodiment 7 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 4.295 to 7.075
- numerical_aperture: 0.375 to 0.606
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
| 1 | 4.295 | 35.79 | 2.08 | 2.288 | 0.5 | 0.08 | 0.074 |
| 2 | 4.741 | 32.87 | 5 | 2.271 | 0.6 | 3 | 0.081 |
| 3 | 5.149 | 30.64 | 7.23 | 2.25 | 0.7 | 5.23 | 0.086 |
| 4 | 7.075 | 23.59 | 14.28 | 2.109 | 1.2 | 12.28 | 0.064 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93 | 2 | 1.82793 | element 1 |
| 2 | -33 | d2 | air |  |
| 3 | 2.8 | 3.3 | 1.49936 | element 2, asphere |
| 4 | -6.913 | d4 | air | asphere |
| 5 | infinity | d5 | 1.57747 | disc |
| 6 | infinity | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -1.08974 | 2.88628E-03 | 3.16847E-06 | -6.03541E-06 | -5.03967E-07 | -6.87062E-08 | -6.17509E-09 | -8.18994E-10 | -2.01841E-10 |
| 4 | -23.5194 | -6.16199E-04 | -1.32179E-04 | -2.76214E-05 | -2.33274E-06 | -1.20936E-07 | 4.53476E-08 | 1.49463E-08 | -1.93636E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.295 | mm | 0.0172 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 4.741 | mm | 0.019 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 5.149 | mm | 0.0206 | printed | Embodiment 7 in text.md |
| f_4 | focal length | position 4 | 7.075 | mm | 0.0283 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the laser diode; the numerical aperture in the table is the printed one on its side.
- The four positions are discs of 0.5, 0.6, 0.7 and 1.2 mm. The light is focused again by moving the
  first lens along the axis; the distance to the light source is printed for each disc.
- The printed numerical apertures at the disc are 0.606, 0.602, 0.598, 0.375. The diaphragm lies 2
  mm in front of surface 3; the text uses it for the disc of 1.2 mm and the full opening of the
  objective for the others.
- Check with real rays: at the back of the disc all rays of the printed aperture miss the axis by at
  most 0.8 µm, for all four discs.
- The table was read by an AI from the text of the patent and traced before it was taken.

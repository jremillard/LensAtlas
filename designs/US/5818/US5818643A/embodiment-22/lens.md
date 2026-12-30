# Optical disc objective with movable collimator, 3 elements, NA 0.606

- lens: US5818643A/embodiment-22
- source: US5818643A
- example: Embodiment 22 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.68 to 6.617
- numerical_aperture: 0.375 to 0.606
- wavelength_um: 0.65
- reading: AI

## Description

An objective for optical discs of different thickness, by Mahk Co., Ltd. from the patent "Optical
objective lens system with variable disk thickness feature". Two lenses, one negative and one
positive, in front of the aspheric objective move along the axis, so that the light is sharp behind
0.5 to 1.2 mm of plastic. The table gives four discs.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The entrance pupil diameter in the table is calculated: 2 × focal length × printed numerical
  aperture.

## System

- Object at infinity.
- Stop: 3 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d6 | d7 | entrance pupil diameter |
|---|---|---|---|---|---|
| 1 | 6.617 | 7.42 | 2.026 | 0.5 | 8.02 |
| 2 | 6.221 | 6.45 | 2.022 | 0.6 | 7.465 |
| 3 | 5.898 | 5.56 | 2.007 | 0.7 | 7.019 |
| 4 | 4.68 | 1.11 | 1.871 | 1.2 | 3.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22 | 2 | 1.82793 | element 1 |
| 2 | -958.33 | d2 | air |  |
| 3 | -60 | 1.5 | 1.82793 | element 2 |
| 4 | 18.312 | 5 | air |  |
| 5 | 2.7 | 3.7 | 1.49936 | element 3, asphere |
| 6 | -5.702 | d6 | air | asphere |
| 7 | infinity | d7 | 1.57747 | disc |
| 8 | infinity | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.798962 | 1.49179E-03 | 1.91505E-05 | -1.69235E-06 | -5.72618E-08 | -3.85959E-09 | -1.41481E-09 | -4.57411E-10 | -1.12038E-10 |
| 6 | -21.9588 | 3.20305E-04 | -1.75942E-05 | -1.73427E-05 | -3.39889E-06 | -3.79829E-07 | 2.69263E-08 | 1.33962E-08 | 7.53364E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.617 | mm | 0.0265 | printed | Embodiment 22 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.006 | printed | Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 6.221 | mm | 0.0249 | printed | Embodiment 22 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.006 | printed | Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 5.898 | mm | 0.0236 | printed | Embodiment 22 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.006 | printed | Embodiment 22 in text.md |
| f_4 | focal length | position 4 | 4.68 | mm | 0.0187 | printed | Embodiment 22 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 0 | mm | 0.006 | printed | Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The four positions are discs of 0.5, 0.6, 0.7 and 1.2 mm. The light is focused again by moving the
  first lens along the axis.
- The printed numerical apertures at the disc are 0.606, 0.6, 0.595, 0.375. The diaphragm lies 2 mm
  in front of surface 5; the text uses it for the disc of 1.2 mm and the full opening of the
  objective for the others.
- Check with real rays: at the back of the disc all rays of the printed aperture miss the axis by at
  most 0.2 µm, for all four discs.
- The table was read by an AI from the text of the patent and traced before it was taken.

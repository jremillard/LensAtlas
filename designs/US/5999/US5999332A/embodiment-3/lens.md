# Camera lens, 4 elements, 100 mm

- lens: US5999332A/embodiment-3
- source: US5999332A
- example: Embodiment 3, tables 5 and 6 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Compact wide-angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6028 behind surface 6, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 18 mm
  for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.7646 | 1.7081 | 1.84666 / 23.8 | element 1 |
| 2 | -68.5991 | 0.442 | air |  |
| 3 | 16.5535 | 5.696 | 1.49023 / 57.6 | element 2, asphere |
| 4 | 16.8806 | 3.2489 | air |  |
| 5 | 59.4368 | 6.017 | 1.713 / 53.9 | element 3 |
| 6 | -59.4368 | 25.7068 | air |  |
| 7 | -28.599 | 3.6167 | 1.49023 / 57.6 | element 4, asphere |
| 8 | -81.6626 | 52.218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.34688 | 1.27987E-07 | -1.29316E-11 | -1.19239E-17 | -1.33152E-24 |
| 7 | -2.22345 | -1.32532E-05 | 5.98541E-11 | 2.94875E-16 | 2.75975E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3, tables 5 and 6 in text.md |
| bf | paraxial focus from the last surface |  | 52.218 | mm | 0.6 | printed | Embodiment 3, tables 5 and 6 in text.md |
| f_F | focal length of the front lens group, surfaces 1 to 6 |  | 62.105 | mm | 0.02 | printed | f_F below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text speaks of an angle of view of about 70 degrees for these lenses, a half field of about 35
  degrees. No number is printed for the single examples.
- The patent prints the distance of the stop as the "position of focus" behind surface 6. The focus
  is not there, so it is read as the place of the stop.
- The K of the patent is 1 for a sphere; 1 is subtracted here.
- The whole system is scaled to a focal length of 100. The printed length from surface 1 to the
  image follows from the table too.
- The table of aspheric constants prints the curvature of surface 7 as 0.059240; the radius of
  -28.5990 gives -0.034966. The radius is right: the printed focal length and back focus follow from
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.

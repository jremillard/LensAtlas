# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-10
- source: US4787721A
- example: Embodiment 10 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
6 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.9, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.038 | 11 | 1.60311 / 60.74 | element 1 |
| 2 | 89.697 | 3.9 | air |  |
| 3 | 200.406 | 4.5 | 1.4914 / 57.82 | element 2, asphere |
| 4 | 419.759 | 4.05 | air |  |
| 5 | -115.402 | 4.5 | 1.84666 / 23.83 | element 3 |
| 6 | 173.053 | 6.13 | air |  |
| 7 | 98.045 | 13.16 | 1.7885 / 45.68 | element 4 |
| 8 | -107.103 | 12.59 | air |  |
| 9 | 389.923 | 6.04 | 1.67003 / 47.15 | element 5 |
| 10 | -149.987 | 10.07 | air |  |
| 11 | -29.066 | 4.53 | 1.4914 / 57.82 | element 6, asphere |
| 12 | -222.175 | 33.80279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.5733E-06 | 2.401E-09 | -8.7607E-12 | 1.3224E-14 | -7.3693E-18 |
| 11 | 0 | 9.7451E-07 | -5.7074E-10 | 1.3471E-11 | -2.2856E-14 | 2.217E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 6, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The radius of surface 12 is printed as "-222,175", with a comma for the point.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.042 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.

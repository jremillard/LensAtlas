# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-18
- source: US4787721A
- example: Embodiment 18 in text.md
- type: camera lens
- elements: 5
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
5 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.9, with a half field of 32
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
| 1 | 48.275 | 9.7 | 1.7545 / 51.57 | element 1 |
| 2 | 116.897 | 6.49 | air |  |
| 3 | -106.352 | 6 | 1.75 / 25.14 | element 2 |
| 4 | 231.932 | 11 | air |  |
| 5 | 82.002 | 11 | 1.713 / 53.93 | element 3 |
| 6 | -106.198 | 0.49 | air |  |
| 7 | 659.748 | 4.99 | 1.4914 / 57.82 | element 4, asphere |
| 8 | 335.649 | 33.8 | air |  |
| 9 | -29.433 | 5.61 | 1.4914 / 57.82 | element 5, asphere |
| 10 | -68.6 | 25.27163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.3802E-06 | -1.195E-09 | 3.4612E-12 | -3.5124E-15 | 1.5744E-20 |
| 9 | 0 | 1.9462E-06 | -7.4822E-09 | 2.8865E-11 | -4.5192E-14 | 3.2909E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the stop is. For the drawings surface 6, in the rear of the front
  lens group, was chosen by tracing: from there the light for the edge of the picture passes the
  lens best.
- The patent also prints the distance of the aspheric surface from its sphere at several heights. It
  does not follow from the printed terms of surface 7, A4 = +0.13802 x 10^-5 and A6 = +0.11950 x
  10^-8. With both negative it follows within 0.0005, and the light meets forty times better. In
  embodiment 17, a similar lens, A4 is negative too.
- The field is told once for the whole invention: about 64 degrees.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.

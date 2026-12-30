# Camera lens, 6 elements, 9.284 mm, f/1.83

- lens: US12663616B2/embodiment-5
- source: US12663616B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.284
- f_number: 1.83
- half_field_deg: 22.045
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens comprising first
to sixth lenses". It has 6 elements with spherical surfaces only. The focal length is 9.284 mm at
f/1.83, with a half field of 22.045 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: 0.52 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.154 | 1 | 1.5168 / 64.21 | element 1 |
| 2 | 8.606 | 3.414 | air |  |
| 3 | 15.6 | 1.56 | 1.8467 / 23.79 | element 2 |
| 4 | -19.46 | 0.078 | air |  |
| 5 | 5.575 | 2.833 | 1.618 / 63.41 | element 3 |
| 6 | -7.362 | 0 | air |  |
| 7 | -7.965 | 0.6 | 1.8467 / 23.79 | element 4 |
| 8 | 4.678 | 0.684 | air |  |
| 9 | -7.264 | 1.073 | 1.804 / 46.57 | element 5 |
| 10 | -7.264 | 0.1 | air |  |
| 11 | 9.753 | 4.94 | 1.804 / 46.57 | element 6 |
| 12 | -25.715 | 2.944 | air |  |
| 13 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 14 | infinity | 5.045 | air |  |
| 15 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.284 | mm | 0.0371 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no aspheric terms for this lens. With spheres only, the rays at the edge of the
  F/1.83 cone don't get through; at 70 percent of the opening the spot is about 10 µm.
- The patent prints d0 = -6.494 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

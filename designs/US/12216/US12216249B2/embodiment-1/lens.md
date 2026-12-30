# Camera lens, 6 elements, 5.55 mm

- lens: US12216249B2/embodiment-1
- source: US12216249B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: not given
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens including six
lenses of +-+-+-or +++-+-refractive powers". It has 6 elements with spherical surfaces only. The
focal length is 5.55 mm, with a half field of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.4451 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0834 | 0.7857 | 1.55 / 56.1 | element 1 |
| 2 | 6.9125 | 0.1546 | air |  |
| 3 | 16.0594 | 0.32 | 1.68 / 19.2 | element 2 |
| 4 | 6.0822 | 0.3555 | air |  |
| 5 | -147.0474 | 0.52 | 1.57 / 37.3 | element 3 |
| 6 | -6.0814 | 0.4247 | air |  |
| 7 | -2.2964 | 0.38 | 1.67 / 20.4 | element 4 |
| 8 | -4.0383 | 0.3121 | air |  |
| 9 | 3.4618 | 0.6658 | 1.55 / 56.1 | element 5 |
| 10 | 376.7872 | 0.8777 | air |  |
| 11 | 6.2525 | 0.5478 | 1.55 / 56.1 | element 6 |
| 12 | 1.8554 | 0.6524 | air |  |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 5.4972). The
  patent means something else, or the number was misread.
- Field: calculated from the printed f × tan(Semi-FOV) = 5.20 mm.

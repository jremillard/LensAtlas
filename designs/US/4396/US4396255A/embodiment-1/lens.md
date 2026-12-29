# Camera lens, 6 elements, 1 mm

- lens: US4396255A/embodiment-1
- source: US4396255A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard photographic lens system". It
has 6 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.116 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.072 | 0.07 | 1.72 / 50.25 | element 1 |
| 2 | 5.078 | 0.002 | air |  |
| 3 | 0.464 | 0.033 | 1.60729 / 49.29 | element 2 |
| 4 | 0.287 | 0.043 | air |  |
| 5 | 0.306 | 0.089 | 1.6825 / 44.65 | element 3 |
| 6 | 0.344 | 0.235 | air |  |
| 7 | -0.327 | 0.024 | 1.76182 / 26.55 | element 4 |
| 8 | -2.525 | 0.008 | air |  |
| 9 | -1.446 | 0.116 | 1.726 / 53.56 | element 5 |
| 10 | -0.387 | 0.002 | air |  |
| 11 | 4.976 | 0.097 | 1.757 / 47.87 | element 6 |
| 12 | -0.826 | 0.918 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.918 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04396255-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file is 40 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

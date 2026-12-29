# Camera lens, 6 elements, 100 mm

- lens: US6366412B1/embodiment-1
- source: US6366412B1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 11.14
- half_field_deg: 17.19
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Lens system for reading images and
image reader". It has 6 elements with spherical surfaces only. The focal length is 100 mm, with a
half field of 17.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.193 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.25 | 5.67 | 1.7608 / 47.8 | element 1 |
| 2 | 128.53 | 0.73 | air |  |
| 3 | 42.84 | 6.04 | 1.4985 / 81.5 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 1.48 | 1.658 / 39.7 | element 3 |
| 6 | 25.04 | 12.25 | air |  |
| 7 | infinity | 11.28 | air | stop |
| 8 | -16.36 | 1.46 | 1.658 / 39.7 | element 4 |
| 9 | -148.39 | 0 | air |  |
| 10 | -148.39 | 6.67 | 1.4985 / 81.5 | element 5 |
| 11 | -23.59 | 0.34 | air |  |
| 12 | -111.13 | 5.52 | 1.7992 / 45.3 | element 6 |
| 13 | -34.51 | 69.8556 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06366412-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent prints the index at the e line and the Abbe number at the d line. The text says f = 101
  mm in one place and 100 mm in another.
- Aperture: the plots of the patent are labelled with this F-number.

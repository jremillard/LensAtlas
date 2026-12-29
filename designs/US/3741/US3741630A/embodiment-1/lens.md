# Camera lens, 10 elements, 1 mm

- lens: US3741630A/embodiment-1
- source: US3741630A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "ULTRA-WIDE ANGLE PHOTOGRAPHIC LENS". It
has 10 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8788 | 0.3404 | 1.5891 / 61 | element 1 |
| 2 | 2.5106 | 2.383 | air |  |
| 3 | 8.4135 | 0.5167 | 1.7847 / 25.6 | element 2 |
| 4 | 18.4891 | 0.2432 | 1.5891 / 61 | element 3 |
| 5 | 2.155 | 1.7556 | air |  |
| 6 | -37.9278 | 0.1945 | 1.67 / 57.3 | element 4 |
| 7 | 2.155 | 0.5957 | 1.6668 / 33 | element 5 |
| 8 | 12.2238 | 1.0057 | air |  |
| 9 | 18.9741 | 0.2432 | 1.7865 / 50.1 | element 6 |
| 10 | 1.3584 | 0.8377 | 1.6032 / 42.3 | element 7 |
| 11 | -5.6012 | 1.521 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | -7.7271 | 0.5678 | 1.5173 / 69.3 | element 8 |
| 14 | -3.1809 | 0.0243 | air |  |
| 15 | 3.3374 | 0.1824 | 1.9229 / 20.9 | element 9 |
| 16 | 2.0547 | 0.6237 | 1.5173 / 69.3 | element 10 |
| 17 | -3.6401 | 4.5855 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 4.5855 | mm | 0.0183 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US03741630-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

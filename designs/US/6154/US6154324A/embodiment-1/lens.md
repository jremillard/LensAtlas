# Camera lens, 9 elements, 123.09 mm, f/3.8

- lens: US6154324A/embodiment-1
- source: US6154324A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 123.09
- f_number: 3.8
- half_field_deg: 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 9
elements with spherical surfaces only. The focal length is 123.09 mm at f/3.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.35 | 5.28 | 1.7859 / 44.2 | element 1 |
| 2 | 163.546 | 4.44 | air |  |
| 3 | 30.938 | 5.93 | 1.618 / 63.4 | element 2 |
| 4 | 59.5 | 2.1 | 1.54072 / 47.2 | element 3 |
| 5 | 19.92 | 15.72 | air |  |
| 6 | -6450 | 3.64 | 1.48749 / 70.2 | element 4 |
| 7 | -44.59 | 3.32 | air |  |
| 8 | -24.14 | 3.92 | 1.64769 / 33.8 | element 5 |
| 9 | -2559.81 | 8.3 | 1.734 / 51.5 | element 6 |
| 10 | -28.36 | 1.5 | air |  |
| 11 | infinity | 2.5 | air | stop |
| 12 | 242.198 | 2.1 | 1.7725 / 49.6 | element 7 |
| 13 | 57.5 | 2.35 | air |  |
| 14 | 315.412 | 2.3 | 1.6779 / 55.3 | element 8 |
| 15 | 98.849 | 16.03 | air |  |
| 16 | 94.754 | 5 | 1.7859 / 44.2 | element 9 |
| 17 | -540 | 76.0037 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.09 | mm | 0.492 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06154324-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this angle.

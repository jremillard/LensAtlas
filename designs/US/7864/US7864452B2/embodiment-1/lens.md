# Camera lens, 6 elements, 6.2 mm, f/5.6

- lens: US7864452B2/embodiment-1
- source: US7864452B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 5.6
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide angle lens". It has 6 elements with spherical surfaces only. The
focal length is 6.2 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.3 | 2 | 1.651 / 55.89 | element 1 |
| 2 | 19.7 | 10.76 | air |  |
| 3 | -64.1 | 1.96 | 1.651 / 55.89 | element 2 |
| 4 | 32.3 | 44 | air |  |
| 5 | 44.5 | 3.86 | 1.722 / 29.25 | element 3 |
| 6 | -14 | 1 | 1.836 / 42.29 | element 4 |
| 7 | 110.1 | 25.5 | air |  |
| 8 | 32.2 | 2.06 | 1.487 / 70.09 | element 5, stop |
| 9 | -8.86 | 1 | 1.785 / 25.75 | element 6 |
| 10 | -14.2 | 37.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 37.9 | mm | 0.152 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07864452-1.ZMX` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The
  printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 5: 3.86 here, 3.96 there.
- Field: the plots of the patent are labelled up to this angle.

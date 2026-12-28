# Fisheye lens, 8 elements, 15.669 mm, f/2.9

- lens: US5434713A/embodiment-1
- source: US5434713A
- example: Embodiment 1 in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.669
- f_number: 2.9
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Nikon Corporation from the patent "Fisheye lens having a short distance
compensating function". It has 8 elements with spherical surfaces only. The focal length is 15.669
mm at f/2.9, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 7 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.258 | 1.7 | 1.64 / 60 | element 1 |
| 2 | 15.165 | 10.25 | air |  |
| 3 | 130.505 | 1.7 | 1.62041 / 60.1 | element 2 |
| 4 | 14.794 | 4 | air |  |
| 5 | 32.412 | 8 | 1.62588 / 35.7 | element 3 |
| 6 | -15.298 | 9 | 1.79668 / 45.4 | element 4 |
| 7 | -38.75 | 10.9883 | air |  |
| 8 | -81.004 | 1.2 | 1.58144 / 40.8 | element 5 |
| 9 | 24.002 | 5 | 1.51823 / 58.9 | element 6 |
| 10 | -20.609 | 0.1 | air |  |
| 11 | 46.733 | 5.5 | 1.5186 / 70 | element 7 |
| 12 | -19.219 | 1.3 | 1.7847 / 26.1 | element 8 |
| 13 | -40.706 | 0.88 | air |  |
| 14 | infinity | 1.2 | 1.5168 / 64.1 |  |
| 15 | infinity | 38.5974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.6686 | mm | 0.0627 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 38.5974 | mm | 0.154 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05434713-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.

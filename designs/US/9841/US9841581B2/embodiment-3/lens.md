# Fisheye lens, 5 elements, 1.7003 mm, f/2.1

- lens: US9841581B2/embodiment-3
- source: US9841581B2
- example: Embodiment 3, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7003
- f_number: 2.1
- half_field_deg: 61
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Kolen from the patent "Photographic lens optical system". It has 5 elements with 6
aspheric surfaces. The focal length is 1.7003 mm at f/2.1, with a half field of 61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.6462 | 0.6 | 1.487489 / 48.75 |  |
| 2 | 3.1 | 1.783 | air |  |
| 3 | 2.769 | 1.5 | 1.5123 / 56.30 | asphere |
| 4 | 1.3258 | 2.569 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 3.1695 | 2.693 | 1.5441 / 56.10 | asphere |
| 7 | -1.4139 | 0.1 | air | asphere |
| 8 | -18.461 | 0.45 | 1.651 / 21.50 | asphere |
| 9 | 1.7925 | 0.125 | air | asphere |
| 10 | 4.6 | 2.2 | 1.651599 / 58.40 |  |
| 11 | -4.6 | 0.04 | air |  |
| 12 | infinity | 0.3 | 1.5168 / 64.17 | plane plate |
| 13 | infinity | 2.24 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.26999 | 5.1735E-03 | -4.1674E-04 | 7.697E-05 | 0 |
| 4 | -0.25714 | 1.4806E-02 | -5.7422E-03 | 3.4191E-03 | -7.0159E-04 |
| 6 | -0.27906 | -3.6668E-03 | -1.6107E-03 | -1.0345E-04 | -6.9825E-04 |
| 7 | -5.0382 | -5.7998E-02 | 1.9996E-02 | -5.888E-03 | 4.7117E-04 |
| 8 | 110 | -7.707E-02 | 2.7988E-02 | -9.6702E-03 | 9.7138E-04 |
| 9 | -9.5709 | -1.9865E-02 | 1.1913E-02 | -3.1643E-03 | 3.8457E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7003 | mm | 0.0068 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the plate the table prints 0.04 mm and, in the row of the image, the back focal length.
  Their sum is the last thickness here.
- The table was read by an AI from the text of the patent and traced before it was taken.

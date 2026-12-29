# Eyepiece, 5 elements, 18.3 mm

- lens: US5726808A/embodiment-1
- source: US5726808A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 3.83
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece lens with wide apparent field of view".
It has 5 elements and one aspheric surface. The focal length is 18.3 mm, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 18.5 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.7 | 4 | 1.713 / 53.9 | element 1 |
| 2 | -18 | 0.2 | air | asphere |
| 3 | 225.7 | 2 | 1.805 / 25.5 | element 2 |
| 4 | 40.2 | 6 | 1.62 / 60.4 | element 3 |
| 5 | -27.6 | 0.2 | air |  |
| 6 | 26.7 | 10.5 | 1.62 / 60.4 | element 4 |
| 7 | -38.9 | 2 | 1.805 / 25.5 | element 5 |
| 8 | 30.3 | 6.8912 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 2 | 0.1 | 9.6E-07 | 1.4E-09 | -1.3E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US05726808-1.zmx` from the page
  [eyepieces](https://www.lens-designs.com/eyepieces) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The formula for the aspheric surfaces is a picture, so the text does not show it. The conic
  constant is read the usual way, 0 for a sphere.
- The Zemax file differs from the patent: thickness of surface 5: 0.2 here, 0.26 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 18.2265). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Aperture: the plots of the patent are labelled with this F-number.

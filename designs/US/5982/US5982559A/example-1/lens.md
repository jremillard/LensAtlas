# Microscope objective, 16 elements, 4.89 mm

- lens: US5982559A/example-1
- source: US5982559A
- example: Example 1 in text.md
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens
system". It has 16 elements with spherical surfaces only. The focal length is 4.89 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 25 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.71.
- Field: image heights up to 0.3075.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0994 | 1.7 | 1.58 / 40.76 | element 1 |
| 2 | 20.7999 | 0.1 | air |  |
| 3 | 12.0994 | 3.75 | 1.55 / 45.87 | element 2 |
| 4 | 128.035 | 6.1 | 1.77 / 50.22 | element 3 |
| 5 | 5.4879 | 3.05 | air |  |
| 6 | -5.2034 | 7.1 | 1.53 / 51.35 | element 4 |
| 7 | -1999.5 | 4.85 | 1.5 / 82.52 | element 5 |
| 8 | -9.5077 | 0.1 | air |  |
| 9 | -25.286 | 1.1 | 1.5 / 56.41 | element 6 |
| 10 | 43.693 | 6.45 | 1.43 / 95.25 | element 7 |
| 11 | -9.5626 | 1.85 | 1.71 / 53.93 | element 8 |
| 12 | -17.3355 | 0.05 | air |  |
| 13 | 20.3123 | 7.05 | 1.43 / 92.25 | element 9 |
| 14 | -15.0998 | 1.3 | 1.61 / 44.41 | element 10 |
| 15 | -68.852 | 0.1 | air |  |
| 16 | 13.3198 | 7.3 | 1.43 / 95.25 | element 11 |
| 17 | -22.1996 | 1.1 | 1.55 / 45.87 | element 12 |
| 18 | 30.77 | 0.1 | air |  |
| 19 | 12.0508 | 3.4 | 1.5 / 82.52 | element 13 |
| 20 | 47.078 | 0.1 | air |  |
| 21 | 6.1507 | 3.35 | 1.5 / 82.52 | element 14 |
| 22 | 9.9147 | 0.1 | air |  |
| 23 | 3.5214 | 3.35 | 1.77 / 50.22 | element 15 |
| 24 | 1.0508 | 0.65 | 1.52 / 58.9 | element 16 |
| 25 | infinity | 0.2814 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US05982559-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- Aperture: the patent prints a numerical aperture of 1.3.
- Field: the plots of the patent are labelled up to an image height of 12.3. Divided by the
  magnification of 40 it is the height at the specimen, where the lens is traced to.

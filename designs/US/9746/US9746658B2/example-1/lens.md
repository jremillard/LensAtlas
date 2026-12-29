# Microscope objective, 20 elements, 9 mm

- lens: US9746658B2/example-1
- source: US9746658B2
- example: Example 1 in text.md
- type: microscope objective
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 20
elements with spherical surfaces only. The focal length is 9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 34 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.3.
- Field: image heights up to 0.75.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.4597 | 1 | 1.63779 / 42.41 | element 1 |
| 2 | 663.5991 | 1 | 1.49702 / 81.54 | element 2 |
| 3 | 15.6607 | 5.025 | air |  |
| 4 | -34.8878 | 1 | 1.49702 / 81.54 | element 3 |
| 5 | -290.9229 | 25.089 | air |  |
| 6 | 199.8224 | 5.43 | 1.63779 / 42.41 | element 4 |
| 7 | -74.7972 | 4.144 | air |  |
| 8 | 31.7625 | 6.884 | 1.73806 / 32.26 | element 5 |
| 9 | 162.4849 | 1.891 | 1.48751 / 70.23 | element 6 |
| 10 | 23.7887 | 5.818 | air |  |
| 11 | 1706.2591 | 1 | 1.67305 / 38.15 | element 7 |
| 12 | 42.001 | 0.624 | air |  |
| 13 | 50.4634 | 7.731 | 1.43876 / 94.93 | element 8 |
| 14 | -30.4321 | 0.1 | air |  |
| 15 | -33.4896 | 1 | 1.63779 / 42.41 | element 9 |
| 16 | -101.8945 | 0.2 | air |  |
| 17 | 94.5855 | 11.485 | 1.43876 / 94.93 | element 10 |
| 18 | -20.2794 | 1.3 | 1.63779 / 42.41 | element 11 |
| 19 | -50.1825 | 0.1 | air |  |
| 20 | 42.322 | 8.018 | 1.43876 / 94.93 | element 12 |
| 21 | -72.956 | 1.5 | 1.63779 / 42.41 | element 13 |
| 22 | 30.8526 | 14.308 | 1.43876 / 94.93 | element 14 |
| 23 | -35.2415 | 0.1 | air |  |
| 24 | 28.6925 | 4.018 | 1.49702 / 81.54 | element 15 |
| 25 | 55.9945 | 0.838 | 1.63779 / 42.41 | element 16 |
| 26 | 40.7739 | 0.1 | air |  |
| 27 | 16.352 | 5.361 | 1.603 / 65.44 | element 17 |
| 28 | 28.201 | 1.043 | 1.63779 / 42.41 | element 18 |
| 29 | 23.7081 | 0.1 | air |  |
| 30 | 16.9951 | 4.612 | 1.603 / 65.44 | element 19 |
| 31 | 17.8211 | 10.09 | 1.883 / 40.76 | element 20 |
| 32 | 12.2481 | 1.942 | air |  |
| 33 | infinity | 0.15 | 1.521 / 56.02 |  |
| 34 | infinity | 0.0008 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US09746658-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 9.11446). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the patent prints a field number of 30, at a magnification of 20, and the light is traced
  backwards here.
- Aperture: the patent prints a numerical aperture of 0.85.

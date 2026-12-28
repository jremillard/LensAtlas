# Microscope objective, 8 elements, 1.114 mm, f/7.14

- lens: US4501474A/embodiment-1
- source: US4501474A
- example: Embodiment 1 in text.md
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.114
- f_number: 7.14
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has 8
elements with spherical surfaces only. The focal length is 1.114 mm at f/7.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 13 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.214 | 0.039 | 1.497 / 81.61 | element 1 |
| 2 | -1.1413 | 0.0146 | 1.7859 / 44.18 | element 2 |
| 3 | 1.1413 | 0.0024 | air |  |
| 4 | 0.1527 | 0.0122 | 1.74 / 31.7 | element 3 |
| 5 | 0.0856 | 0.0598 | 1.497 / 81.61 | element 4 |
| 6 | 0.4352 | 0.046 | air |  |
| 7 | -0.2241 | 0.0122 | 1.6425 / 58.37 | element 5 |
| 8 | 0.1657 | 0.0383 | 1.64769 / 33.8 | element 6 |
| 9 | -0.1624 | 0.13 | air |  |
| 10 | -0.0808 | 0.0146 | 1.7865 / 50 | element 7 |
| 11 | 0.0973 | 0.1216 | air |  |
| 12 | 0.5497 | 0.0284 | 1.741 / 52.68 | element 8 |
| 13 | -0.1876 | 0.1908 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.114 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04501474-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.

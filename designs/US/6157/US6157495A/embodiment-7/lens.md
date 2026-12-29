# Stereo microscope objective, 6 elements, 90 mm

- lens: US6157495A/embodiment-7
- source: US6157495A
- example: Embodiment 7
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd. from the patent "Afocal zoom lens system
for stereoscopic microscopes". It has 6 elements with spherical surfaces only. The focal length is
90 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.076 | 7.42 | 1.48749 / 70.2 | element 1, patent surface 10 |
| 2 | -161.881 | 3.93 | air | patent surface 9 |
| 3 | -48.693 | 5.52 | 1.6445 / 40.8 | element 2, patent surface 8 |
| 4 | 35.247 | 21.47 | 1.65016 / 39.4 | element 3, patent surface 7 |
| 5 | -55.65 | 1.29 | air | patent surface 6 |
| 6 | 121.073 | 12.18 | 1.49799 / 81.6 | element 4, patent surface 5 |
| 7 | -51.128 | 5.54 | 1.6445 / 40.8 | element 5, patent surface 4 |
| 8 | 63.42 | 1.25 | air | patent surface 3 |
| 9 | 79.696 | 8.67 | 1.641 / 56.9 | element 6, patent surface 2 |
| 10 | -139.139 | 75.331 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 75.331 | mm | 0.301 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.

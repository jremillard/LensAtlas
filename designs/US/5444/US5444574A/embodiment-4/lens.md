# Endoscope objective, 8 elements, 1 mm, f/5.088

- lens: US5444574A/embodiment-4
- source: US5444574A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.088
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Electronic image pickup
apparatus equipped with means for eliminating moire". It has 8 elements with spherical surfaces
only. The focal length is 1 mm at f/5.088.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10.3935 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.8575.
- Image plane: on the last surface or just behind it (the sensor is cemented to the filter). The
  last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2376 | 1.883 / 40.78 | element 1 |
| 2 | 0.5877 | 0.6713 | air |  |
| 3 | 2.1437 | 0.4852 | 1.64769 / 33.8 | element 2 |
| 4 | -1.1471 | 0.1114 | air |  |
| 5 | infinity | 0.0223 | air | stop |
| 6 | infinity | 0.297 | 1.52287 / 59.89 | element 3 |
| 7 | infinity | 0.0223 | air |  |
| 8 | infinity | 1.1136 | 1.52 / 74 | element 4 |
| 9 | infinity | 0.0742 | air |  |
| 10 | 2.7122 | 0.8166 | 1.51633 / 64.15 | element 5 |
| 11 | -0.8444 | 0.224 | 1.84666 / 23.78 | element 6 |
| 12 | -2.1696 | 0.5197 | air |  |
| 13 | 2.8953 | 0.5197 | 1.7725 / 49.66 | element 7 |
| 14 | infinity | 1.2177 | 1.52287 / 59.89 | element 8 |
| 15 | infinity | 0.02966226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 carries an optical low-pass filter that blurs the finest details on purpose. The text
  prints its coefficients E to K. It is left out here: the surface is taken as a plane, as printed
  in the table.
- Lengths are for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

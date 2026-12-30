# Endoscope objective, 7 elements, 1 mm, f/5.535

- lens: US5444574A/embodiment-3
- source: US5444574A
- example: Embodiment 3 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.535
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Electronic image pickup
apparatus equipped with means for eliminating moire". It has 7 elements with spherical surfaces
only. The focal length is 1 mm at f/5.535.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9.8592 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.8134.
- Image plane: on the last surface or just behind it (the sensor is cemented to the filter). The
  last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2254 | 1.883 / 40.78 | element 1 |
| 2 | 0.5365 | 0.3521 | air |  |
| 3 | 1.5395 | 0.9225 | 1.64769 / 33.8 | element 2 |
| 4 | -0.9365 | 0.1056 | air |  |
| 5 | infinity | 0.0211 | air | stop |
| 6 | infinity | 0.2817 | 1.52287 / 59.89 | element 3 |
| 7 | infinity | 0.0211 | air |  |
| 8 | infinity | 1.0563 | 1.52 / 74 | element 4 |
| 9 | infinity | 0.819 | air |  |
| 10 | 1.6405 | 1.2622 | 1.72916 / 54.68 | element 5 |
| 11 | -1.6059 | 0.6232 | 1.84666 / 23.78 | element 6 |
| 12 | infinity | 0.2817 | 1.52287 / 59.89 | element 7 |
| 13 | infinity | 0.04254564 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 carries an optical low-pass filter that blurs the finest details on purpose. The text
  prints its coefficients E to K. It is left out here: the surface is taken as a plane, as printed
  in the table.
- Lengths are for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

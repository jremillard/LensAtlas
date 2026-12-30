# Endoscope objective for use in water, 0.56 mm F/4.15, 129 degrees

- lens: US11234580B2/example-1
- source: US11234580B2
- example: Example 1 of the objective optical system, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.56
- f_number: 4.153
- wavelength_um: 0.5876
- reading: AI

## Description

The objective of a thin endoscope for the bladder, by Olympus, from the patent "Endoscope
illuminating optical system". Its flat front face and its field are laid out for use in water, where
it sees 129 degrees across the diagonal.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9 from surface 1, in water of the index 1.33304.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.751.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.76820 / 71.79 |  |
| 2 | 0.639 | 0.27 | air |  |
| 3 | infinity | 0.25 | 2.00330 / 28.27 |  |
| 4 | 1.961 | 0.11 | air |  |
| 5 | infinity | 0.3 | 1.52134 / 74.98 | filter plate |
| 6 | infinity | 0.03 | air |  |
| 7 | infinity | 0.87 | 2.00330 / 28.27 | aperture stop |
| 8 | -1.243 | 0.05 | air |  |
| 9 | -9.813 | 0.3 | 2.00330 / 28.27 |  |
| 10 | 1.717 | 0.86 | 1.72916 / 54.68 |  |
| 11 | -1.345 | 0.05 | air |  |
| 12 | 2.838 | 0.87 | 1.48749 / 70.23 |  |
| 13 | -1.108 | 0.3 | 1.92286 / 18.90 |  |
| 14 | -2.439 | 0.28 | air |  |
| 15 | infinity | 1.1 | 1.51633 / 64.14 | cover glass; the image lies on its rear face |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in air |  | 0.56 | mm | 0.002 | printed | table of example 1 |
| h_diagonal | real image height of the chief ray | field angle 64.7 degrees in water | 0.751 | mm | 0.002 | printed | table of example 1 |
| h_horizontal | real image height of the chief ray | field angle 59.35 degrees in water | 0.706 | mm | 0.002 | printed | table of example 1 |
| h_vertical | real image height of the chief ray | field angle 38.15 degrees in water | 0.482 | mm | 0.002 | printed | table of example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of water, 1.33304 at the d line, is not printed; it is the usual value.
- Rays traced through the center of the stop at 64.7, 59.35 and 38.15 degrees in water meet the
  image at 0.7509, 0.7058 and 0.4820 mm, as printed.
- The picture is sharpest for the printed distances although the paraxial image of the object lies
  0.03 mm behind the image plane.
- The patent is about the resin window that spreads the light of two fiber bundles over the scene;
  its data are in tables 1 and 2 of the text.
- The table was read by an AI from the text of the patent and traced before it was taken.

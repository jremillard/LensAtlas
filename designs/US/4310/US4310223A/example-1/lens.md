# Projection lens for ultra-fiche, 8 elements, 6.17 mm, f/1.35

- lens: US4310223A/example-1
- source: US4310223A
- example: TABLE of FIG. 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.17
- f_number: 1.35
- half_field_deg: 12.58
- magnification: -0.007692
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a microfiche reader, by 3M. It enlarges the picture on the film 130 times. The table
starts at the screen; the film lies behind a glass plate, so that dust on the plate stays out of
focus. It resolves 320 line pairs per mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 783.165 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -88.58 | 2.65 | 1.784701 / 26.08 |  |
| 2 | -43.879 | 2.2 | air |  |
| 3 | 39.994 | 4.56 | 1.784701 / 26.08 |  |
| 4 | -93.767 | 2.85 | 1.517417 / 52.29 |  |
| 5 | 5.573 | 14.43 | air |  |
| 6 | infinity | 5.59 | air | stop, diameter 7.13 |
| 7 | -69.023 | 1.53 | 1.784701 / 26.08 |  |
| 8 | 20.506 | 3.49 | 1.603112 / 60.70 |  |
| 9 | -14.5415 | 0.1 | air |  |
| 10 | 21.5 | 1.88 | 1.603112 / 60.70 |  |
| 11 | -42.52 | 0.13 | air |  |
| 12 | 10.9 | 5.1 | 1.603112 / 60.70 |  |
| 13 | -57.54 | 2.8 | 1.784701 / 26.08 |  |
| 14 | 26.86 | 4.55 | air |  |
| 15 | infinity | 3.175 | BK7 | glass plate over the film |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | TABLE in text.md |
| magnification | magnification from the screen to the film |  | -0.007692 |  | 4e-05 | printed | TABLE in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification of 130 is the one from the film to the screen. The light goes the other way
  here, from the screen to the film, so it is 1/130.
- The object distance is the printed 838.2 mm from object to image, less the length of the lens.
- The table names only "glass plate". BK7 is used here.
- The table has the Abbe number 60.07 at the elements 6 and 7 and 60.70 at element 5, the claims
  have 60.70 for all three. The index is the same, so 60.70 is right.
- The table was read by an AI from the text of the patent and traced before it was taken.

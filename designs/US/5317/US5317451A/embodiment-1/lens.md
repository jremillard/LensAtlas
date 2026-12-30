# Albada viewfinder with a half mirror, 4 elements, 0.42 times

- lens: US5317451A/embodiment-1
- source: US5317451A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Albada finder". It has 4
elements and shows the scene 0.42 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3000 from surface 1.
- Stop: 15 behind surface 8, as printed in the patent.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1031.757 | 1.5 | 1.49176 / 57.4 | element 1 |
| 2 | 14.086 | 3.74 | air |  |
| 3 | -39.549 | 2 | 1.49176 / 57.4 | element 2 |
| 4 | 90.95 | 14.6 | air |  |
| 5 | infinity | 3 | 1.49176 / 57.4 | element 3 |
| 6 | -30.808 | 9.7 | air |  |
| 7 | infinity | 1.96 | 1.49176 / 57.4 | element 4 |
| 8 | -61.896 | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.42 |  | 0.006 | printed | Embodiment 1 in text.md |
| fo | focal length of the objective, surfaces 1 to 4 |  | -18.22 | mm | 0.03 | printed | Table 5 in text.md |
| fe | focal length of the eyepiece, surfaces 5 to 8 |  | 44.42 | mm | 0.05 | printed | Table 5 in text.md |
| element_1 | focal length of element 1 |  | -29.06 | mm | 0.116 | printed | Table 5 in text.md |
| element_2 | focal length of element 2 |  | -55.77 | mm | 0.223 | printed | Table 5 in text.md |
| element_3 | focal length of element 3 |  | 62.65 | mm | 0.251 | printed | Table 5 in text.md |
| element_4 | focal length of element 4 |  | 125.87 | mm | 0.503 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye ("eye ring"), printed with a diameter of 3 mm.
- Calculated for an object at infinity: magnification 0.420; the light reaches the eye with -1.14
  diopters. For an object at 3 m it is -1.20 diopters.
- The patent prints -1.2 diopters for an object at 3 m, a lens length of 36.5 mm and an eye relief
  of 15 mm; all follow.
- Surface 5 carries the bright frame and surface 4 a half mirror that shows it to the eye. This
  second path (the "albada system") is not in the table here.
- The table was read by an AI from the text of the patent and traced before it was taken.

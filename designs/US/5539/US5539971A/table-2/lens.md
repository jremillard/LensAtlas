# Relay module of a disposable endoscope, all plastic, no rods, 1:1

- lens: US5539971A/table-2
- source: US5539971A
- example: Table 2, in text.md
- type: relay
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- wavelength_um: 0.5461
- reading: AI

## Description

One relay module of a throwaway endoscope made only of molded plastic lenses with much air between
them, instead of long glass rods. Two equal halves face each other. In each half a thin field lens
stands near the image and an air-spaced pair of two plastics corrects the colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The patent prints no Abbe number.

## System

- Object at a distance of 3 from surface 1.
- Stop: 17.9576 behind surface 6, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.7719 | 1 | 1.595010 | polystyrene |
| 2 | -25.2978 | 26.63402 | air |  |
| 3 | 36.8239 | 2 | 1.493795 | acrylic |
| 4 | -9.2329 | 0.1 | air |  |
| 5 | -8.9663 | 1 | 1.590081 | polycarbonate |
| 6 | -19.1574 | 35.91516 | air |  |
| 7 | 19.1574 | 1 | 1.590081 | polycarbonate |
| 8 | 8.9663 | 0.1 | air |  |
| 9 | 9.2329 | 2 | 1.493795 | acrylic |
| 10 | -36.8239 | 26.63402 | air |  |
| 11 | 25.2978 | 1 | 1.595010 | polystyrene |
| 12 | 58.7719 | 3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 3 | mm | 0.6 | printed | space to the image plane |
| m | magnification |  | -1 |  | 0.01 | printed | identical halves |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the acrylic lens in row J is missing. It is the same lens as in row D.
- The text puts the aperture stop into the spacer of a module without its exact place. The halves
  are equal, so it is taken in the middle.
- The patent gives air the index 1.0003. Here air is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Close-up lens for an underwater camera, used in water

- lens: US5148195A/in-water
- source: US5148195A
- example: Table 1, lens in water, in text.md
- type: close-up lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A close-up lens by Kodak that a diver can put on and take off under water. The space between its two
elements is sealed and always holds air. The spaces in front of the lens and behind it fill with
whatever is around, air or water. In air mostly the first element has power. In water the last
curved face and the window of the camera take over. In both cases an object 1 m away looks far away
for the camera, so the focus stays the same.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The light leaves the window parallel. The last thickness is a choice.

## System

- Object at a distance of 1000 from surface 1, in a medium 1.333.
- Stop: surface 7.
- Aperture: 27.5 mm diameter at the stop.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.6178 | 4 | 1.51872 |  |
| 2 | 98.2831 | 0.5 | air | sealed air space behind |
| 3 | 66.5579 | 2 | 1.74795 |  |
| 4 | 52.6518 | 15 | 1.333 |  |
| 5 | infinity | 1.5 | 1.51872 | window of the camera |
| 6 | infinity | 13.7332 | air | window of the camera |
| 7 | infinity | 100 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| collimation | divergence of the light behind the window | object at 1000 mm | 0 | 1/m | 0.002 | printed | text above table 1: same focus in air and under water |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: 1000 mm in water, printed.
- Aperture: the table says 55 mm lens, F-number 2. This is the camera lens, which is not in the
  table. The stop is given the diameter 55/2 = 27.5 mm.
- Check: with an object at 1000 mm the light behind the window is parallel both in air and in water
  (the image lies more than 1000 m away). This proves the table.
- Index of the water: not printed. 1.333 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.

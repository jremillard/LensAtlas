# Endoscope objective, 7 elements, 0.96 mm, f/5.63

- lens: US6582362B2/embodiment-2
- source: US6582362B2
- example: Second Embodiment in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.96
- f_number: 5.63
- half_field_deg: 72.9
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope that can look at tissue from very near. Instead of moving a
lens, it changes the voltage on a layer of liquid crystal.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 12.3 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2854 | 1.883 / 40.78 | element 1 |
| 2 | 0.6261 | 0.3777 | air |  |
| 3 | infinity | 0.1924 | 1.51399 / 75 | plate |
| 4 | infinity | 0.0103 | air |  |
| 5 | 3.6661 | 1.3155 | 1.7725 / 49.6 | element 2 |
| 6 | -1.2411 | 0.0621 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 0.0944 | 1.74 / 28.28 | plate |
| 9 | infinity | 0.0312 | 1.524 / 30.2 | liquid crystal, element 3 |
| 10 | -5.3843 | 0.2361 | 1.56384 / 60.67 | element 4 |
| 11 | 5.3843 | 0.0312 | 1.524 / 30.2 | liquid crystal, element 5 |
| 12 | infinity | 0.0944 | 1.74 / 28.28 | plate |
| 13 | infinity | 0.0504 | air |  |
| 14 | infinity | 0.1924 | 1.51399 / 75 | plate |
| 15 | infinity | 0.049 | air |  |
| 16 | 3.5817 | 0.8067 | 1.6968 / 55.53 | element 6 |
| 17 | -0.7899 | 0.1737 | 1.84666 / 23.78 | element 7 |
| 18 | -3.1151 | 0.8206 | air |  |
| 19 | infinity | 0.6205 | 1.51633 / 64.15 | plate |
| 20 | infinity | 0.7757 | 1.52287 / 59.89 | plate |
| 21 | infinity | 3.2016e-06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the image height is 1 mm.
- In the near setting (f = 0.89, object at 2.2) the voltage on the liquid crystal changes its index.
  The patent does not print the new index, so only the normal setting is given.
- The table was read by an AI from the text of the patent and traced before it was taken.

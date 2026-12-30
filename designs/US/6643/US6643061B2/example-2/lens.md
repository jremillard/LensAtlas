# Oil microscope condenser, NA 1.37, 10 mm

- lens: US6643061B2/example-2
- source: US6643061B2
- example: Example 2 of structure, FIG. 32
- type: microscope condenser
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The lens under the stage of a microscope that lights the specimen from below, by Olympus. A drop of
oil joins it to the slide, so that it fills objectives up to a numerical aperture of 1.37.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.25 in front of surface 1.
- Entrance pupil diameter 27.4.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.66 | 9 | 1.56873 / 63.2 | element 1 |
| 2 | -21.71 | 1.9 | 1.78472 / 25.7 | element 2 |
| 3 | -61.47 | 0.3 | air |  |
| 4 | 12.79 | 6.4 | 1.58913 / 61.0 | element 3 |
| 5 | 24.9 | 0.3 | air |  |
| 6 | 7.07 | 8 | 1.62041 / 60.3 | element 4 |
| 7 | -34.01 | 1.1 | 1.72825 / 28.5 | element 5 |
| 8 | infinity | 1.687302 | 1.515 / 43.1 | element 6 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.02 | printed | text behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space of 0.6 mm between the lens and the stage is filled with immersion oil. In parallel light
  the lens forms its image 1.69 mm behind it, measured in oil: 1.1 mm above the stage, where the
  specimen lies on its slide.
- The patent moves two half-moon shields near the pupil of this lens. They cut the light on one
  side, so that clear specimens become visible at low magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

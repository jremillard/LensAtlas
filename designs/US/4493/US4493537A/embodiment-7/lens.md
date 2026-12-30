# Endoscope objective, 5 elements, 1 mm

- lens: US4493537A/embodiment-7
- source: US4493537A
- example: Embodiment 7 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 57.823
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 57.823 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0129.
- Half field: 57.823 degrees.
- Image plane: the paraxial image of the object. The patent prints S = 0.838 for its distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.5568 | 0.5043 | 1.58913 / 60.97 | element 1 |
| 2 | 0.8358 | 1.2423 | air |  |
| 3 | infinity | 0.369 | air | stop |
| 4 | -39.4208 | 1.0578 | 1.6968 / 55.52 | element 2 |
| 5 | -2.2932 | 0.123 | air |  |
| 6 | 8.9076 | 1.1193 | 1.51728 / 69.56 | element 3 |
| 7 | -2.9702 | 0.123 | air |  |
| 8 | 2.7349 | 1.8696 | 1.618 / 63.38 | element 4 |
| 9 | -1.5664 | 0.4305 | 1.84666 / 23.9 | element 5 |
| 10 | -363.0739 | 0.8375442 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |
| img | paraxial image from the last surface |  | 0.838 | mm | 0.004 | printed | Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 57.823 deg | 0.881 | mm | 0.01 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints n3 = 1.5728 for this glass (Abbe number 69.56). It is 1.51728 as in
  the other embodiments: the printed focal length, image distance and image height then all follow.
- The table was read by an AI from the text of the patent and traced before it was taken.

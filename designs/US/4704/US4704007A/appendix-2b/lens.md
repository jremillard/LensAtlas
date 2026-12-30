# Endoscope objective that is also a microscope, position touching the object, 40.1x, NA 0.5

- lens: US4704007A/appendix-2b
- source: US4704007A
- example: Appendix 2B, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.1023
- magnification: -40.11219
- numerical_aperture: 0.5
- wavelength_um: 0.5461
- reading: AI

## Description

The objective at the tip of an endoscope that goes from an overview to a microscope picture. For the
microscope view, shown here, the flat front lens touches the tissue and the objective moves far away
from the relay. For an overview it moves close to the relay, and the same negative front lens then
makes a wide angle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The patent prints no Abbe number, only a dispersion
  factor of its own.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.792266 | LaF 21 |
| 2 | 2.93014 | 0.25 | air |  |
| 3 | infinity | 0.346655 | air | stop |
| 4 | 51.294217 | 0.4 | 1.812647 | SF 6 |
| 5 | 2.348542 | 1 | 1.747949 | LaF N2 |
| 6 | -1.637301 | 0.802218 | air |  |
| 7 | 7.775985 | 0.4 | 1.812647 | SF 6 |
| 8 | 2.013554 | 0.9 | 1.585648 | BaF 3 |
| 9 | -3.673853 | 86.0183 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1023 | mm | 0.004 | printed | effective focal length |
| m | magnification |  | -40.11219 |  | 0.8 | printed |  |
| bf | image distance |  | 86.0183 | mm | 1.6 | printed | back focal length |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object touches surface 1. The stop has a diameter of 0.600 (d_3 in the appendix). In this
  position the text says that it has no function; it works in the overview.
- The printed image distance is a best focus for three colors. At this magnification 1 mm on the
  image side is less than 0.001 mm on the object side.
- The index of LaF N2 is printed as n_6. It belongs to n_56.
- The table was read by an AI from the text of the patent and traced before it was taken.

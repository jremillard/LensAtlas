# Endoscope objective that is also a microscope, position touching the object, 40.0x, NA 0.5

- lens: US4704007A/appendix-1a
- source: US4704007A
- example: Appendix 1A, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.0665
- magnification: -39.969367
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
| 1 | infinity | 0.25 | 1.792266 | LaF 21 |
| 2 | 1.798864 | 0.3 | air |  |
| 3 | infinity | 0.759514 | air | stop |
| 4 | -13.198478 | 1 | 1.885793 | LaSF 31 |
| 5 | -1.798864 | 0.1 | air |  |
| 6 | 8.851848 | 0.6 | 1.855035 | SF 57 |
| 7 | 1.798864 | 1 | 1.554398 | PSK 3 |
| 8 | -3.077912 | 85.5176 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.0665 | mm | 0.004 | printed | effective focal length |
| m | magnification |  | -39.969367 |  | 0.8 | printed |  |
| bf | image distance |  | 85.5176 | mm | 1.6 | printed | back focal length |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object touches surface 1. The stop has a diameter of 0.600 (d_3 in the appendix). In this
  position the text says that it has no function; it works in the overview.
- The printed image distance is a best focus for three colors. At this magnification 1 mm on the
  image side is less than 0.001 mm on the object side.
- The table was read by an AI from the text of the patent and traced before it was taken.

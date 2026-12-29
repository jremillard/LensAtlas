# Endoscope objective, 7 elements, 1 mm, f/2.5

- lens: US5087989A/embodiment-3
- source: US5087989A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 60
- magnification: -0.0449
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 7 elements and one aspheric surface. The focal length is 1 mm at f/2.5, with a
half field of 60 degrees. It is used at a magnification of -0.0449.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 20.6461 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.0564 | 0.6194 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 1.1808 | 0.8258 | air |  |
| 3 | 4.5076 | 0.9635 | 1.84666 / 23.78 | element 2 |
| 4 | -1.927 | 0.4129 | 1.72916 / 54.68 | element 3 |
| 5 | 1.2597 | 0.2065 | air |  |
| 6 | infinity | 0.0275 | air | stop |
| 7 | infinity | 0.9635 | 1.6968 / 55.52 | element 4 |
| 8 | -2.7929 | 0.1376 | air |  |
| 9 | infinity | 1.6517 | 1.56384 / 60.69 | element 5 |
| 10 | -1.3976 | 0.3441 | air | conic |
| 11 | 2.5318 | 2.3399 | 1.51633 / 64.15 | element 6 |
| 12 | -2.3399 | 0.9635 | 1.84666 / 23.78 | element 7 |
| 13 | infinity | -0.00004116712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.2093E-02 | -2.6078E-04 |
| 10 | -0.7409 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 60.0 deg | 1.33 | mm | 0.0266 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 1.07829). The
  patent means something else, or the number was misread.
- The object distance is printed. The magnification and the last thickness are calculated from it.

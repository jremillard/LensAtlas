# Projection objective for lithography at 193 nm, 14 lenses and 2 mirrors, NA 1.2 in water

- lens: US8730572B2/table-4
- source: US8730572B2
- example: Table 4 in text.md
- type: lithography, lenses and mirrors
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.2
- wavelength_um: 0.193
- reading: AI

## Description

Lens for printing the finest structures of chips. It images a mask onto a wafer, four times smaller,
with light of 193 nm and water between the last lens and the wafer. By Carl Zeiss SMT GmbH, from the
patent "Catadioptric projection objective" (figure 4). A first group of lenses makes an intermediate
image, two concave mirrors that face each other image it once more, and a last group of lenses
images it onto the wafer. All parts share one straight axis. 14 lenses of fused silica and 2
mirrors, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are for 193 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 35.793949 from surface 1.
- Stop: surface 23.
- Numerical aperture at the object 0.3.
- Field: object heights up to 66.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 120.118526 | 42.934369 | 1.5607857 | fused silica, semi-diameter 90.022 |
| 2 | sphere | 412.405523 | 126.645729 | air | semi-diameter 87.381 |
| 3 | sphere | 633.242338 | 22.659816 | 1.5607857 | fused silica, semi-diameter 61.491 |
| 4 | sphere | -210.086581 | 46.042292 | air | semi-diameter 60.076 |
| 5 | sphere | 130.137899 | 30.712802 | 1.5607857 | fused silica, semi-diameter 61.678 |
| 6 | sphere | -522.603119 | 34.752273 | air | semi-diameter 61.093 |
| 7 | sphere | -1187.517919 | 12 | 1.5607857 | fused silica, semi-diameter 59.563 |
| 8 | sphere | 114.106019 | 28.350504 | air | semi-diameter 59.307 |
| 9 | sphere | 222.108344 | 30.902208 | 1.5607857 | fused silica, semi-diameter 68.301 |
| 10 | sphere | -299.15163 | 256.466683 | air | semi-diameter 69.608 |
| 11 | even asphere | -150.205889 | -216.466684 | mirror | semi-diameter 144.702 |
| 12 | even asphere | 198.80711 | 372.659505 | mirror | semi-diameter 143.838 |
| 13 | sphere | 281.738211 | 19.28133 | 1.5607857 | fused silica, semi-diameter 93.203 |
| 14 | sphere | 125.854932 | 30.787413 | air | semi-diameter 85.622 |
| 15 | sphere | 774.983336 | 12 | 1.5607857 | fused silica, semi-diameter 86.014 |
| 16 | sphere | 190.931672 | 31.687547 | air | semi-diameter 88.47 |
| 17 | sphere | -741.767142 | 42.517621 | 1.5607857 | fused silica, semi-diameter 90.935 |
| 18 | sphere | -141.29554 | 16.921402 | air | semi-diameter 95.293 |
| 19 | sphere | 161.709504 | 50.734927 | 1.5607857 | fused silica, semi-diameter 110.341 |
| 20 | even asphere | 256.329089 | 15.962417 | air | semi-diameter 100.811 |
| 21 | sphere | 231.628153 | 52.349429 | 1.5607857 | fused silica, semi-diameter 101.677 |
| 22 | sphere | -355.162157 | 24.394096 | air | semi-diameter 100.975 |
| 23 | sphere | infinity | 0 | air | stop, semi-diameter 90.786 |
| 24 | sphere | 298.995001 | 34.357885 | 1.5607857 | fused silica, semi-diameter 87.38 |
| 25 | sphere | -413.984465 | 1 | air | semi-diameter 84.467 |
| 26 | sphere | 175.550604 | 30.458976 | 1.5607857 | fused silica, semi-diameter 75.285 |
| 27 | sphere | 577.927994 | 1 | air | semi-diameter 68.756 |
| 28 | sphere | 62.317914 | 30.663962 | 1.5607857 | fused silica, semi-diameter 53.826 |
| 29 | sphere | 131.702852 | 0.1 | air | semi-diameter 46.784 |
| 30 | sphere | 50 | 29.329548 | 1.5607857 | fused silica, semi-diameter 36.877 |
| 31 | sphere | infinity | 3 | 1.4366769 | water, to the image, semi-diameter 21.061 |
| 32 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -0.536388 | 0 | 1.4E-13 | -1.27E-17 | 1.6E-21 | -8.54E-26 | 2.08E-30 |
| 12 | -0.289717 | 0 | 1.67E-15 | 7.77E-21 | 1.74E-23 | -1.14E-27 | 3.15E-32 |
| 20 | 0 | 1.38E-07 | 1.67E-12 | -1.05E-16 | 6.8E-21 | -2.06E-24 | 1.25E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 35.7939 in front of surface 1 | 3 | mm | 0.002 | printed | Table 4 in text.md |
| h | height of the image | chief ray from the object height 66, printed as semi-diameter of the image | 17.019 | mm | 0.02 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays over the whole field reach the printed semi-diameters of the surfaces within 1 to 2 percent
  at the printed numerical aperture.
- A few edge rays miss the image point by up to 0.1 to 0.3 mm. The design has only three aspheric
  surfaces, and their coefficients are printed with three digits.
- The field used in the scanner lies off the axis, so that the light passes the two mirrors.
- The table was read by an AI from the text of the patent and traced before it was taken.

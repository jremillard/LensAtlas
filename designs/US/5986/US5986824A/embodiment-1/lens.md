# Lithography lens for 248 nm, NA 0.7, 1/4, embodiment 1

- lens: US5986824A/embodiment-1
- source: US5986824A
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 27
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Large NA projection lens system with aplanatic lens element for excimer laser
lithography".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.

## System

- Object at a distance of 92.999777 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.175.
- Field: image heights up to 13.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 24.729516 | 1.508379 |  |
| 2 | -289.7698 | 0.611721 | air |  |
| 3 | 340.7777 | 21.295436 | 1.508379 |  |
| 4 | -1113.00903 | 0.697787 | air |  |
| 5 | 239.14655 | 21.963611 | 1.508379 |  |
| 6 | -1914.26381 | 0.5 | air |  |
| 7 | 284.65574 | 18 | 1.508379 |  |
| 8 | 108.87196 | 21.313869 | air |  |
| 9 | -507.02565 | 12.5 | 1.508379 |  |
| 10 | 154.48689 | 37.462553 | air |  |
| 11 | -193.43441 | 12.5 | 1.508379 |  |
| 12 | 1336.94963 | 24.818545 | air |  |
| 13 | -124.90781 | 18 | 1.508379 |  |
| 14 | -623.38366 | 10.265845 | air |  |
| 15 | -238.98236 | 32.271981 | 1.508379 |  |
| 16 | -163.47761 | 0.5 | air |  |
| 17 | -889.19487 | 32.605338 | 1.508379 |  |
| 18 | -238.08656 | 1.043433 | air |  |
| 19 | 1737.55771 | 43.05904 | 1.508379 |  |
| 20 | -282.81729 | 0.5 | air |  |
| 21 | 461.58616 | 41.018603 | 1.508379 |  |
| 22 | -568.75787 | 0.5 | air |  |
| 23 | 319.39892 | 23.848667 | 1.508379 |  |
| 24 | 817.64562 | 0.5 | air |  |
| 25 | 194.52398 | 45.508712 | 1.508379 |  |
| 26 | 326.82142 | 7.992541 | air |  |
| 27 | 767.80357 | 22 | 1.508379 |  |
| 28 | 132.63856 | 35.629375 | air |  |
| 29 | -238.48643 | 18 | 1.508379 |  |
| 30 | 170.83985 | 47.194956 | air |  |
| 31 | -135.5646 | 22 | 1.508379 |  |
| 32 | -1715.56407 | 15.62695 | air |  |
| 33 | -482.69013 | 49.373979 | 1.508379 |  |
| 34 | -193.34448 | 18.789661 | air |  |
| 35 | infinity | 15 | air | stop |
| 36 | infinity | 31.657796 | 1.508379 |  |
| 37 | -350.623 | 0.5 | air |  |
| 38 | 1379.62016 | 27.105727 | 1.508379 |  |
| 39 | -693.79419 | 0.5 | air |  |
| 40 | 368.84674 | 30 | 1.508379 |  |
| 41 | 255.93485 | 15.15659 | air |  |
| 42 | 446.84164 | 45.821503 | 1.508379 |  |
| 43 | -441.30108 | 0.5 | air |  |
| 44 | 260.34308 | 29.188126 | 1.508379 |  |
| 45 | 724.80453 | 0.5 | air |  |
| 46 | 125.66145 | 38.154054 | 1.508379 |  |
| 47 | 201.01694 | 0.5 | air |  |
| 48 | 95.89268 | 38.414327 | 1.508379 |  |
| 49 | 63.65515 | 32.68776 | air |  |
| 50 | 388.03305 | 20.139182 | 1.508379 |  |
| 51 | 2328.36225 | 0.5 | air |  |
| 52 | 179.77412 | 18 | 1.508379 |  |
| 53 | 56.38618 | 0.5 | air |  |
| 54 | 48.22876 | 23.332388 | 1.508379 |  |
| 55 | 563.63845 | 16.220579 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 26.5 mm.
- With NA 0.7 the path difference on the axis is 0.011 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
